# Inspirar Informática — campanha de R$ 100/mês sem taxas + análise da plataforma (03/12/2026)

> **F** = fato nos arquivos · **E** = estimativa (conta minha) · **H** = hipótese. Durin, com o modelo do Fíli e os pareceres do Telchar e do Pelennor. Fíli e Telchar ainda não revisaram esta versão.
> Modelo para refazer a conta: `python3 modelos/simulador-campanha-r100.py` (e `-v real` para o mês a mês). Mesma estrutura do simulador do Fíli, para o resultado ser comparável.

## Resumo executivo
1. **Rentável: com 8 alunos pagando.** A R$ 100, cada aluno contribui com **R$ 84,60/mês** (descontados 10% de inadimplência e 6% de imposto) e o custo fixo é **R$ 611** (Giovana 50% + R$ 130 de outros custos do Fíli). Equilíbrio = 7,2 alunos (E). No plano atual (R$ 150) eram 5.
2. **No cenário realista a operação fica positiva já em fevereiro/27**, o 1º mês de cobrança, e recupera os **R$ 430** gastos em dezembro e janeiro no mesmo mês (E). No pessimista (8 alunos em fevereiro), em abril.
3. **Computadores: a 1ª compra (de 2 para 4 máquinas) cai de março para junho** no realista, se só 50% da margem vai ao Fundo (E). Com **100% da margem**, abril. A 2ª onda (6 máquinas) fica em setembro nos dois casos. No pessimista, **nenhuma compra em 2027**.
4. **O custo da campanha é a velocidade do caixa, não o equilíbrio.** Sem matrícula e sem kit não há entrada: cada aluno novo deixa de render R$ 250 no 1º mês e rende R$ 100. Com a mesma demanda, o ano cai de **R$ 31,9 mil para R$ 15,9 mil de margem** (−50%).
5. **Para empatar com o plano atual, a campanha precisa de ~1,9× os alunos** (~60 em dezembro, contra 32). Isso pede 8 máquinas, e acima de 6 máquinas o limite passa a ser a Giovana (66 vagas). Preço baixo não paga sozinho a diferença, a menos que a demanda de fato dobre (H).
6. **Falta dinheiro para o começo:** não há entradas em dezembro. Os R$ 430 iniciais e o notebook de teste (R$ 980) teriam de sair do caixa dos sócios (hoje sem reserva).

## 1. Premissas
| Item | Valor | Origem |
|---|---|---|
| Mensalidade | **R$ 100**, 12 meses, sem matrícula, sem kit, sem Colônia paga | Pedido de hoje |
| 1ª cobrança | Fevereiro/27 (Colônia 11–15/01 grátis; Giovana em janeiro: R$ 200) | F, plano atual |
| Inadimplência / imposto | 10% / 6% (hipótese; o contador pode elevar para ~7–8,5%) | Fíli |
| Giovana | 50% = R$ 481/mês; estresse: 100% = R$ 962 | Fíli; vínculo indefinido (pend. 15) |
| Outros custos | R$ 130/mês fixos | Simulador do Fíli (não detalha o que são) |
| Vagas | máquinas × 11 horários de tutoria (1 aula/semana) | Telchar |
| Compra | +2 máquinas (R$ 1.960) quando há dinheiro **e** ocupação do mês seguinte > 70% | Fíli |
| Demanda | **as mesmas curvas do Fíli** (14 alunos em fev → 32 em dez no realista). É uma hipótese forte: ninguém mediu demanda a R$ 100 | — |

## 2. Resultado por cenário (R$ 100, Giovana 50%, Fundo com 50% da margem)
| Cenário | Alunos fev → dez | Equilíbrio mensal | Recupera os R$ 430 | Fundo chega a R$ 1.960 | Compras de máquinas | Margem em 2027 |
|---|---|---|---|---|---|---|
| Pessimista | 8 → 14 | **Fev** | Abr | Nov (mas ocupação < 70%) | **nenhuma** | R$ 4,3 mil |
| **Realista** | 14 → 32 | **Fev** | Fev | **Jun** | Jun (4 máq.), Set (6) | R$ 15,9 mil |
| Otimista | 20 → 46 | **Fev** | Fev | Mai | Mai (4), Jul (6) | R$ 24,5 mil |
| Realista +30% de demanda (H) | 18 → 42 | Fev | Fev | Mai | Mai (4), Jul (6) | R$ 21,9 mil |
Com **100% da margem** no Fundo (sem formar colchão): realista compra em **abril** e **setembro**; otimista em **março** e **abril**.

**Realista, mês a mês (E):**
| | Dez | Jan | Fev | Mar | Abr | Mai | Jun | Jul | Ago | Set | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Alunos | 0 | 0 | 14 | 18 | 21 | 22 (1 na fila) | 22 (2 na fila) | 24 | 27 | 29 | 32 |
| Margem do mês (R$) | −100 | −330 | 573 | 912 | 1.166 | 1.250 | 1.250 | 1.419 | 1.673 | 1.842 | 2.096 |
| Máquinas | 2 | 2 | 2 | 2 | 2 | 2 | **4** | 4 | 4 | **6** | 6 |
**Fila de espera em maio e junho:** com 2 máquinas só cabem 22 alunos. A demanda passa disso **antes** de o dinheiro da 2ª máquina chegar.

## 3. Comparação com o plano atual (R$ 150 + matrícula R$ 100 + Fundador), mesma demanda realista
| | Plano atual | R$ 100 sem taxas |
|---|---|---|
| Receita em 2027 | R$ 41,6 mil | R$ 24,5 mil |
| Margem em 2027 | R$ 31,9 mil | R$ 15,9 mil |
| Equilíbrio | ~5 alunos | ~8 alunos |
| Entrada por aluno novo (1º mês) | R$ 250 | R$ 100 |
| 1ª compra (→ 4 máquinas) | Março | **Junho** (abril com 100% da margem) |
| 2ª compra (→ 6 máquinas) | Setembro | Setembro |
| Caixa antes da 1ª aula | R$ 2,8 mil em dezembro (Fundadores) | **−R$ 430** |
Para fechar R$ 4.320/mês de receita (meta do plano 2027), a R$ 100 são **48 alunos** (contra 32 a R$ 150), que exigem 6 máquinas (E).

## 4. Sensibilidades (realista, Fundo 50%)
| Mudança | Recupera o capital | 1ª compra | Margem 2027 |
|---|---|---|---|
| Base | Fev | Jun | R$ 15,9 mil |
| **Giovana 100% (R$ 962)** | **Abr** | **Ago** | **R$ 9,8 mil**; equilíbrio **13 alunos** |
| Imposto de 8,5% | Fev | Jun | R$ 15,2 mil |
| Inadimplência de 20% | Fev | Jun | R$ 13,3 mil |
| Custo de R$ 8/aluno (impressão de certificado e portfólio) | Fev | Jun | R$ 13,7 mil |
**O que mais pesa é o vínculo da Giovana.** Se o custo dela na Informática é o rateio cheio, o 1º computador atrasa dois meses. Os R$ 962 são o salário atual dela no polo; o custo extra de vir de manhã é desconhecido (pend. 15, 30).

## 5. Análise da plataforma (Telchar, check-up de 20/11, correções e parecer de 01/12)
**O que existe (F):** um arquivo HTML único (~445 KB) por perfil, **40 aulas e 7 testes**, simuladores de Word, Excel e PowerPoint, digitação, quizzes, estrelas e certificado. Passou em **123 de 123 verificações**, em notebook e celular. Tem Modo Colônia (5 missões liberadas pela tutora com PIN), cópia de segurança por arquivo ou código, gabaritos para a tutora e registro de tempo por passo (este último **pronto, não publicado**, aguardando seu OK).
| Ponto | Situação | Impacto na campanha de R$ 100 |
|---|---|---|
| **Progresso só no notebook** | Cada criança usa sempre o mesmo notebook; cópia de segurança diária da tutora. Banco de dados real (Supabase + Vercel) só depois de 25/01 | Com 20–40 alunos em 4–6 notebooks, o backup manual vira rotina pesada e é o maior risco de perder dados |
| **Sem painel dos pais** | A tela existe só com alunos fictícios; meta de 31/01/27 | **Não vender.** A R$ 100 o pai compara com cursos mais baratos; a prova social é a Mostra, o portfólio e as fotos autorizadas |
| **Versão Níveis** (Bronze, Prata, Ouro) | Prevista para 25/01; roteiros prontos só para E1–E9 de 14 encontros do Bronze; Prata e Ouro são só matriz | Com contrato de 12 meses a R$ 100, o conteúdo precisa durar o ano inteiro; o risco 21 (conteúdo raso) segue aberto até o teste de 12/12 |
| **Atualizar a plataforma** | Cada versão nova tem de ser copiada em todos os notebooks | O custo de operação cresce com as máquinas; congelar a versão em 27/12 |
| **Tutora** | Giovana é o limite: 6 crianças por horário × 11 horários = 66 vagas | A R$ 100 a receita máxima da operação é ~R$ 5,9 mil/mês (66 × R$ 90); acima disso é preciso 2ª tutora |
| **LGPD de menores** | O termo é de outro projeto; sem foto nem nome completo até a revisão (18/12) | Campanha de preço baixo vai atrair volume; sem termo, nada de divulgação com imagem de criança |
| **Mantenedor único** | A plataforma depende do Júnior; tempo dele é o gargalo (risco 23) | Mais alunos = mais pedidos de ajuste e suporte |
**Nota técnica (o que falta para suportar a escala):** hospedagem e banco de dados (pend. 66), painel dos pais e login, termo LGPD, atalho de salvar do Word nos notebooks reais e teste em Windows 11 com teclado ABNT2. O custo de hospedagem não está levantado: precisa ser pesquisado antes de afirmar que cabe no plano gratuito (H).

## 6. Opções para decidir (recomendações aguardam seu OK)
| Opção | O que é | Prós | Contras |
|---|---|---|---|
| **A. R$ 100 para todos, sem taxas** | Como pedido | Mensagem simples; barreira de entrada baixa | Margem cai pela metade; 1ª compra em junho; **conflita com o Fundador** (quem paga R$ 350 sai pior que o aluno novo); exige demanda ~1,9× para empatar |
| **B. R$ 100 de entrada, só para os 20 primeiros** (contrato assinado até 31/01) | Depois R$ 130–150 | Mantém o gancho e protege a margem; enche a 1ª onda de vagas | Preço de lista passa a depender de Raniel; precisa de regra clara |
| **C. R$ 100 com 1ª mensalidade paga na assinatura** | Não é taxa; é antecipar a mensalidade | Cada aluno traz R$ 100 já em dezembro/janeiro; acelera a 1ª compra | Exige caixinha separada e cláusula de reembolso |
| **D. Manter R$ 150 + matrícula** | Plano atual | Maior margem e compras em março | Menos atraente; depende do preço do Raniel (R$ 130 ou menos?) |
**Recomendação do Durin (E):** **B ou C**. O R$ 100 funciona como oferta de lançamento, não como preço permanente, porque a conta só fecha se a demanda dobrar. **Antes de decidir, falta o preço e o formato do Raniel** (pend. 17, 39, 49), que estão vencidos.

## Alertas
- **Decisão de 20/11:** o Pacote Fundador (R$ 50 + jan e fev antecipados) fica **mais caro que a campanha geral**. Se a campanha de R$ 100 for adiante, é preciso decidir o que acontece com ele.
- **Capital inicial de R$ 430** (dez e jan) **mais R$ 980** do notebook de teste: sem entradas, esse dinheiro sai dos sócios.
- **Giovana a 100% estraga a conta:** vínculo indefinido (pend. 15).
- **Demanda é hipótese.** Se a campanha de R$ 100 atrair menos de 8 alunos em fevereiro, o mês dá prejuízo.
- Imposto de 6% ainda não confirmado pelo contador (pend. 37).

## Próximas ações
| # | O quê | Quem | Até |
|---|---|---|---|
| 1 | Decidir entre as opções A, B, C ou D (mesa de decisões) | Júnior + Indianara | 04/12 |
| 2 | Cliente oculto no Raniel: preço, formato, carga | Celeborn + quem o Júnior indicar | 04/12 |
| 3 | Fíli e Telchar revisarem este modelo (custos de R$ 130, 100% da Giovana, hospedagem) | Fíli, Telchar | 08/12 |
| 4 | Definir vínculo e custo da Giovana | Sócios + Orthanc | 05/12 |
| 5 | OK de publicação do registro de tempo e abertura da caixinha Pix do Fundo | Júnior | 04/12 |

---

## Anexo — R$ 100 só para os 20 primeiros, 100% da margem no caixa, compra de 2 máquinas sempre que possível (03/12)

**Regra simulada (E):** os 20 primeiros contratos pagam R$ 100; os seguintes pagam R$ 150 + matrícula R$ 100. Toda a margem entra no caixa; sempre que o caixa cobre R$ 1.960 (2 máq.), compra. Teto de 10 máq. Caixa começa em zero (ponto baixo de −R$ 430 em jan, capital dos sócios). Simulador: `python3 modelos/simulador-campanha-r100.py --promo20`.

| Cenário (curvas do Fíli, H) | 20 vagas cheias | Compras (nº de máq. após) | Margem 2027 | Caixa dez/27 |
|---|---|---|---|---|
| Pessimista | não enche em 2027 | Ago (4), Nov (6) | R$ 4.862 | R$ 942 |
| **Realista** | **Abr** | **Abr (4), Mai (6), Jul (8), Ago (10)** | **R$ 19.907** | **R$ 12.067** |
| Otimista | Fev | Mar (4), Abr (6), Mai (8/10) | R$ 35.859 | R$ 28.019 |
| Real +30% | Mar | Mar, Abr, Mai, Jun | R$ 30.872 | R$ 23.032 |

**Realista, mês a mês:** margem positiva já em fev (+R$ 573); 32 alunos em dez; margem mensal de dez R$ 2.604.

**Sensibilidades (realista):** Giovana a 100% (R$ 962) → compras Jun–Out, margem R$ 14.035. Inadimplência 20% → compras Mai–Ago, R$ 16.913. Imposto 8,5% → R$ 19.187. Após os 20 a R$ 130 sem matrícula → R$ 17.713. Colchão de R$ 1.500 no caixa → 1ª compra só em mai. 20 vagas lotadas já em fev (escassez) → 4 compras de mar a jun, R$ 26.290.

**Ressalvas:** (1) a regra ignora a trava de 70% de ocupação; (2) o caixa chega a R$ 87 em maio, sem reserva; (3) acima de 6 máq. o limite é a Giovana (66 vagas) e o custo dela provavelmente passa de 50%; (4) o preço após os 20 é premissa minha; (5) demanda é hipótese do Fíli; (6) conflito do Pacote Fundador com a promoção segue em aberto.

**Próxima ação:** Fíli e Telchar revisam até 08/12; Júnior decide o preço após os 20.
