"""
Simulador da campanha "R$ 100 por mês, sem matrícula e sem material" — Inspirar Informática.

Mesma estrutura do simulador do Fíli (modelos/simulador-fundo-informatica.py), para dar resultado comparável:
  custos = rateio da Giovana + imposto sobre a receita + R$ 30 (a partir de jan) + R$ 100 fixos
  vagas  = máquinas x 11 horários de tutoria por semana (1 aula/semana por aluno)
  compra = +2 máquinas (R$ 1.960) quando o Fundo tem o dinheiro E a ocupação do mês seguinte passa de 70%
Mudanças da campanha: mensalidade única de R$ 100, SEM entradas (matrícula, kit, Colônia paga), 1ª cobrança em fevereiro.
Premissas do Fíli mantidas: imposto 6% (hipótese), inadimplência 10%, Giovana 50% = R$ 481/mês.

Uso:  python3 modelos/simulador-campanha-r100.py            (resumo de todos os cenários)
      python3 modelos/simulador-campanha-r100.py -v real    (tabela mês a mês de um cenário)
"""
import sys

MESES = ["Dez/26", "Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez/27"]
# Curvas de alunos pagantes (as mesmas do simulador do Fíli, para isolar o efeito do preço e das taxas)
CURVAS = {
    "pess": [0, 0, 8, 10, 11, 12, 12, 11, 13, 14, 15, 15, 14],
    "real": [0, 0, 14, 18, 21, 23, 24, 24, 27, 29, 31, 32, 32],
    "otim": [0, 0, 20, 26, 30, 33, 35, 36, 39, 42, 44, 46, 46],
}
CURVAS["real+30%"] = [round(a * 1.3) for a in CURVAS["real"]]  # hipótese: preço menor atrai mais gente

HORARIOS = 11      # horários de tutoria por semana (Telchar)
ONDA = 1960        # 2 máquinas equipadas (R$ 980 cada)
TETO_FUNDO = 5000
COLCHAO = 1500


def simular(curva, preco=100.0, giovana=481.0, imposto=0.06, inad=0.10, x=0.5,
            extra_aluno=0.0, maquinas=2, jan_cobra=False):
    fundo = oper = reserva = caixa = 0.0
    nb = maquinas
    linhas, compras = [], []
    atingiu_onda = None
    for i, mes in enumerate(MESES):
        demanda = curva[i]
        vagas = nb * HORARIOS
        al = min(demanda, vagas)
        espera = demanda - al
        paga = (i >= 2) or (jan_cobra and i == 1)
        rec = al * preco * (1 - inad) if paga else 0.0
        gio = 0 if i == 0 else (round(0.416 * giovana) if i == 1 else giovana)
        cust = gio + rec * imposto + (0 if i == 0 else 30) + 100 + al * extra_aluno
        marg = rec - cust
        caixa += marg
        if marg > 0:
            p_fundo = x * marg if fundo < TETO_FUNDO else 0.0
            resto = marg - p_fundo
            fundo += p_fundo
            if oper < COLCHAO:
                add = min(resto, COLCHAO - oper)
                oper += add
                resto -= add
            reserva += resto
        else:
            oper += marg  # prejuízo sai do colchão (pode ficar negativo = capital inicial necessário)
        if atingiu_onda is None and fundo >= ONDA:
            atingiu_onda = mes
        compra = ""
        prox = curva[i + 1] if i + 1 < len(MESES) else demanda
        while prox / (nb * HORARIOS) > 0.70 and fundo >= ONDA:
            fundo -= ONDA
            nb += 2
            compra += f"+2 máq. (->{nb}) "
            compras.append((mes, nb))
        linhas.append(dict(mes=mes, demanda=demanda, al=al, espera=espera, rec=rec, cust=cust, marg=marg,
                           caixa=caixa, fundo=fundo, oper=oper, reserva=reserva, nb=nb,
                           ocup=al / vagas, compra=compra))
    return linhas, compras, atingiu_onda


def resumo(linhas, compras, atingiu_onda):
    marg = [l["marg"] for l in linhas]
    be = next((l["mes"] for k, l in enumerate(linhas) if all(m >= 0 for m in marg[k:]) and k >= 2), "não no ano")
    pay = next((l["mes"] for k, l in enumerate(linhas) if l["caixa"] >= 0 and k >= 2), "não no ano")
    pior = min(l["caixa"] for l in linhas)
    return dict(
        equilibrio=be, payback=pay, capital_inicial=-pior if pior < 0 else 0,
        fundo_1960=atingiu_onda or "não no ano",
        compras=", ".join(f"{m}: {n} máq." for m, n in compras) or "nenhuma no ano",
        margem_ano=sum(marg), receita_ano=sum(l["rec"] for l in linhas),
        alunos_dez=linhas[-1]["al"], espera_max=max(l["espera"] for l in linhas),
        nb_final=linhas[-1]["nb"],
    )


def imprimir_tabela(nome, linhas):
    print(f"== {nome}")
    print("mês    dem  al esp  receita   custo   margem   caixa acum  fundo  máq ocup  compra")
    for l in linhas:
        print(f"{l['mes']:6} {l['demanda']:3} {l['al']:3} {l['espera']:3} {l['rec']:8.0f} {l['cust']:7.0f} {l['marg']:8.0f} "
              f"{l['caixa']:10.0f} {l['fundo']:7.0f} {l['nb']:3} {l['ocup']:4.0%}  {l['compra']}")


def estavel(preco=100.0, giovana=481.0, imposto=0.06, inad=0.10):
    """Margem mensal em regime (sem entradas) e meses para juntar R$ 1.960, por número de alunos."""
    fixo = giovana + 130
    unit = preco * (1 - inad) * (1 - imposto)
    print(f"Contribuição por aluno: R$ {unit:.2f}/mês · custo fixo: R$ {fixo:.0f}/mês · equilíbrio: {fixo / unit:.1f} alunos")
    print("alunos   margem/mês   meses p/ R$ 1.960 (50% da margem)   (100% da margem)")
    for n in (8, 10, 12, 16, 22, 30, 44, 48):
        m = n * unit - fixo
        if m > 0:
            print(f"{n:5}   {m:10.0f}   {ONDA / (0.5 * m):10.1f}                          {ONDA / m:6.1f}")
        else:
            print(f"{n:5}   {m:10.0f}   {'—':>10}                          {'—':>6}")


def simular_promo(curva, n_promo=20, preco_promo=100.0, preco_reg=150.0, matricula_reg=100.0,
                  giovana=481.0, imposto=0.06, inad=0.10, colchao=0.0, max_maq=10, maquinas=2):
    """R$ 100 para os n_promo primeiros contratos; depois preço regular (+ matrícula).
    100% da margem vai para o caixa da empresa; sempre que o caixa permite (e sobra o colchão), compra 2 máquinas."""
    caixa = 0.0
    nb = maquinas
    ativos_promo = ativos_reg = 0
    al_ant = 0
    linhas, compras = [], []
    vagas_cheias = None
    for i, mes in enumerate(MESES):
        vagas = nb * HORARIOS
        al = min(curva[i], vagas)
        espera = curva[i] - al
        novos = max(0, al - al_ant)
        n_prom = min(novos, max(0, n_promo - (ativos_promo)))
        n_regn = novos - n_prom
        ativos_promo += n_prom
        ativos_reg += n_regn
        al_ant = al
        cobra = i >= 2
        mens = (ativos_promo * preco_promo + ativos_reg * preco_reg) * (1 - inad) if cobra else 0.0
        mat = n_regn * matricula_reg if cobra else 0.0
        rec = mens + mat
        gio = 0 if i == 0 else (round(0.416 * giovana) if i == 1 else giovana)
        cust = gio + rec * imposto + (0 if i == 0 else 30) + 100
        marg = rec - cust
        caixa += marg
        if vagas_cheias is None and ativos_promo >= n_promo:
            vagas_cheias = mes
        compra = ""
        while caixa - ONDA >= colchao and nb < max_maq:
            caixa -= ONDA
            nb += 2
            compra += f"+2 máq. (->{nb}) "
            compras.append((mes, nb))
        linhas.append(dict(mes=mes, demanda=curva[i], al=al, promo=ativos_promo, reg=ativos_reg, espera=espera,
                           rec=rec, cust=cust, marg=marg, caixa=caixa, nb=nb, compra=compra))
    return linhas, compras, vagas_cheias


def imprimir_promo(nome, linhas):
    print(f"== {nome}")
    print("mês    al  R$100  reg  fila  receita   custo   margem   caixa  máq  compra")
    for l in linhas:
        print(f"{l['mes']:6} {l['al']:3} {l['promo']:5} {l['reg']:4} {l['espera']:4} {l['rec']:8.0f} {l['cust']:7.0f} {l['marg']:8.0f} {l['caixa']:7.0f} {l['nb']:4}  {l['compra']}")


def resumo_promo(linhas, compras, cheias):
    marg = [l["marg"] for l in linhas]
    be = next((l["mes"] for k, l in enumerate(linhas) if k >= 2 and all(m >= 0 for m in marg[k:])), "não no ano")
    return dict(equilibrio=be, cheias=cheias or "não no ano", compras=", ".join(f"{m}: {n} máq." for m, n in compras) or "nenhuma",
                margem_ano=sum(marg), receita_ano=sum(l["rec"] for l in linhas), alunos_dez=linhas[-1]["al"],
                caixa_final=linhas[-1]["caixa"], pior_caixa=min(l["caixa"] for l in linhas), nb=linhas[-1]["nb"],
                marg_dez=linhas[-1]["marg"], fila=max(l["espera"] for l in linhas))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--promo20":
        if len(sys.argv) > 2:
            l, c, v = simular_promo(CURVAS[sys.argv[2]])
            imprimir_promo(sys.argv[2], l)
            sys.exit()
        print("### R$ 100 para os 20 primeiros; depois R$ 150 + matrícula R$ 100; 100% da margem no caixa; compra de 2 máq. sempre que possível")
        for nome, curva in CURVAS.items():
            r = resumo_promo(*simular_promo(curva))
            print(f"{nome:9} 20 vagas cheias={r['cheias']:7} equil.={r['equilibrio']:6} compras: {r['compras']:48} máq.={r['nb']:2} alunos dez={r['alunos_dez']:3} "
                  f"margem ano=R$ {r['margem_ano']:6.0f} caixa dez=R$ {r['caixa_final']:6.0f} pior caixa=R$ {r['pior_caixa']:5.0f} margem dez=R$ {r['marg_dez']:5.0f} fila={r['fila']}")
        print("\n-- Sensibilidades (cenário real)")
        for rot, kw in [("base (R$150 + matrícula R$100 após os 20)", {}),
                        ("após os 20: R$ 130 sem matrícula", dict(preco_reg=130.0, matricula_reg=0.0)),
                        ("após os 20: R$ 150 sem matrícula", dict(matricula_reg=0.0)),
                        ("Giovana 100% (R$ 962)", dict(giovana=962)),
                        ("manter colchão de R$ 1.500 no caixa", dict(colchao=1500)),
                        ("imposto 8,5%", dict(imposto=0.085)), ("inadimplência 20%", dict(inad=0.20)),
                        ("20 vagas lotadas já em fev (escassez)", "lotadas")]:
            if kw == "lotadas":
                cv = [0, 0, 20, 24, 26, 28, 29, 29, 31, 33, 35, 36, 36]  # hipótese: o gancho enche as 20 vagas logo
                r = resumo_promo(*simular_promo(cv))
            else:
                r = resumo_promo(*simular_promo(CURVAS["real"], **kw))
            print(f"{rot:44} equil.={r['equilibrio']:6} compras: {r['compras']:42} máq.={r['nb']:2} margem ano=R$ {r['margem_ano']:6.0f} caixa dez=R$ {r['caixa_final']:6.0f} alunos dez={r['alunos_dez']}")
        sys.exit()
    if len(sys.argv) > 2 and sys.argv[1] == "-v":
        nome = sys.argv[2]
        l, c, a = simular(CURVAS[nome])
        imprimir_tabela(nome, l)
        sys.exit()
    print("### Regime (sem entradas)")
    estavel()
    print("\n### Cenários (R$ 100, sem matrícula/material; Giovana 50%, imposto 6%, inad. 10%)")
    for x in (0.5, 1.0):
        print(f"\n-- Fundo recebe {x:.0%} da margem")
        for nome, curva in CURVAS.items():
            l, c, a = simular(curva, x=x)
            r = resumo(l, c, a)
            print(f"{nome:9} equil.={r['equilibrio']:6} payback={r['payback']:6} capital inicial=R$ {r['capital_inicial']:.0f} "
                  f"Fundo R$1.960 em {r['fundo_1960']:8} | compras: {r['compras']} | margem no ano=R$ {r['margem_ano']:.0f} "
                  f"| alunos dez={r['alunos_dez']} fila máx={r['espera_max']}")
    print("\n### Sensibilidade (cenário real, Fundo 50%)")
    for rot, kw in [("base", {}), ("Giovana 100% (R$ 962)", dict(giovana=962)), ("imposto 8,5%", dict(imposto=0.085)),
                    ("inadimplência 20%", dict(inad=0.20)), ("custo de R$ 8/aluno (impressão)", dict(extra_aluno=8))]:
        l, c, a = simular(CURVAS["real"], **kw)
        r = resumo(l, c, a)
        print(f"{rot:34} equil.={r['equilibrio']:6} payback={r['payback']:6} Fundo R$1.960 em {r['fundo_1960']:8} | {r['compras']} | margem ano=R$ {r['margem_ano']:.0f}")
