# Artes da Black Week UniCesumar (polo Pinhão): guia para continuar

**Última atualização:** 30/11/2026 · **Responsável:** Merry (Marketing), pela Direção (Durin) · Júnior aprova tudo.

## O que existe (pasta `relatorios/artes-black-week/`)
| Peça | Arquivos finais | Estado |
|---|---|---|
| Administração (feed) | `instagram-1080x1350/administracao.png` + `legenda-administracao.md` | Aprovada pelo Júnior |
| Administração (stories/status, sem preço) | `stories-1080x1920/administracao-story-status.png` | Pronta |
| Carrossel de gestão (4 telas) | `instagram-1080x1350/carrossel-gestao-1de4…4de4.png` + `legenda-carrossel-gestao.md` | Publicado em 25–27/11; o Instagram cortou em 1:1 e precisou ser repostado em 4:5 (pend. 86) |
| Stories com preço (Adm. R$ 191,16 · Contábeis R$ 200,52 · Pedagogia R$ 196,92) | `stories-1080x1920/story-*.png` (sem faixa) e `story-*-so-hoje.png` (faixa "BLACK FRIDAY · SÓ HOJE", só valia em 27/11) | Prontas |
| Rascunhos antigos | `01…08-*.png` na pasta principal, `artes.html` | Substituídos pelos finais acima |

Ainda **não geradas** (pend. 87): carrossel de Pedagogia/licenciaturas, "Matrícula em 3 passos", Black Friday "3 caminhos" no novo padrão, stories de atendimento até 20h.

## Dados fixos
WhatsApp do polo **(42) 99988-6565** · Polo UniCesumar Pinhão, Rua XV de Novembro, nº 54, Sala 2, Centro, Pinhão, Paraná · Instagram @unicesumarpinhao · Palavras-chave: GESTÃO, PROFESSOR, TÉCNICO.

## Regras de conteúdo (do plano da Black Week e das decisões do Júnior)
- Sem "EAD" nos títulos dos cursos. Licenciatura/Pedagogia = **semipresencial, com encontros no polo**; nunca "100% EAD/online"; não informar a frequência dos encontros até o consultor confirmar.
- Nunca prometer emprego, salário ou aprovação. Não citar concorrente.
- "% OFF" só com a **nota do desconto** (na tela final do carrossel e na legenda). Desconto real ≠ anunciado: valores de 25/11 = 55% real ("60%" no site); valores de 27/11 = 64% real ("70%"). Dúvida → usar "até".
- Antes de publicar: vigência confirmada pelo consultor (pend. 50/85). "Só hoje" só com data final confirmada.
- Carrossel: selo preto "60% OFF" (sem "ATÉ") no canto inferior esquerdo das telas 1–3; endereço, WhatsApp e nota do desconto **só na última tela**; sem numeração (1/4).

## Padrão técnico (CLAUDE.md §3.2)
Feed/carrossel **1080 x 1350 (4:5)**; stories/status **1080 x 1920 (9:16)**, ~250 px livres em cima e embaixo; PNG. Passar tudo por `ferramentas/padronizar-arte.py`.
- `ferramentas/selo-60-off.py`: desenha o selo preto sobre uma arte (`python3 ferramentas/selo-60-off.py ENTRADA SAIDA X_CENTRO Y_CENTRO ESCALA`).
- `ferramentas/stories-preco/`: gera stories com preço por código (HTML + Playwright). Edite `gerar.py` (lista de cursos, preços, foto) e rode `python3 gerar.py && node shot.js`; versão com faixa: `gerar-sohoje.py` + `shot-sohoje.js`.

## Lições do Gemini (para não repetir)
1. Anexar sempre a **logo oficial** + uma arte aprovada como referência de estilo; peças seguintes, também a anterior como referência de layout.
2. O Gemini **erra texto e número** (já saiu telefone com dígito faltando, "mercado trabalho", "te a ajuda") e **não obedece o tamanho**. Corrigir direto na imagem por código, não insistir no prompt; não confiar em "remover" elementos por edição: gerar de novo ou editar por código.
3. Prompt por **uma peça por vez**, completo, sem blocos para juntar (o Júnior se perde com blocos).
4. No Instagram, escolher **"Original"/4:5** no ícone de proporção ao postar (o padrão cortou em 1:1).

## Estado em 11/12/2026: peças finais (todas passam por `ferramentas/padronizar-arte.py`; originais do Gemini em `gemini-originais/`)
**Black Week prorrogada** (pasta `black-week-prorrogada/`, faixa preta "PRORROGADA" sem data, tag "BOLSA PARA O CURSO TODO", palavra-chave ADM/PROFESSOR/TÉCNICO)
| Peça | Story | Feed |
|---|---|---|
| Pedagogia (R$ 546,99 por R$ 196,92) | `pedagogia-story-1080x1920-gemini-margem.png` | `pedagogia-feed-1080x1350-gemini.png` |
| Administração (R$ 530,99 por R$ 191,16) | `administracao-story-1080x1920-gemini-margem.png` | `administracao-feed-1080x1350-gemini.png` |
| Técnico em Segurança do Trabalho (R$ 495,48 por R$ 178,37) | `tecnico-seguranca-story-1080x1920-gemini-margem.png` | `tecnico-seguranca-feed-1080x1350-gemini.png` |
| Pós Educação Especial Inclusiva (R$ 360,99 por R$ 129,96) | `pos-educacao-especial-story-...-margem.png` | só story |
| Técnico em Contabilidade (R$ 355,94 por R$ 99,00) | `tecnico-contabilidade-story-...-margem.png` | só story |

Legendas do feed: `legendas-black-week-feed.md`.

**Stories sem campanha, "Bolsa de 60% para o curso todo"** (pasta `stories-cursos/`, sem faixas, sem preço, rodapé "Consulte as condições no polo")
Educação Física, Ciências Contábeis, Investigação e Perícia Judicial, Técnico em RH (selo "SÓ 12 MESES"), Pós em Enfermagem Clínica (faixa "NOVIDADE EM PINHÃO - PR") e **Bacharel em Inteligência Artificial** (Cyber Week, visual tecnológico com faixa azul e chip "NOVIDADE EM PINHÃO - PR").

**Regras novas (decisões do Júnior, 30/11 a 08/12)**
- Datas confirmadas pelo Júnior; não depende mais do consultor. Black Week = "PRORROGADA" sem data; Cyber Week 01–14/12.
- "Pinhão - PR" em destaque sob o título; subtítulo "Graduação EAD" / "Curso técnico EAD" / "Pós-graduação EAD".
- Prompts para o Gemini sempre em inglês, com os textos da arte em português. Referência de layout = story aprovado; logo oficial anexa.
- O Gemini não aplica a margem de segurança do topo nem acerta o rodapé: corrigir por código (descer 150 px e refazer o rodapé em Inter).
- Gerador por código (reserva): `ferramentas/artes-campanhas/` (Black/Cyber, story e feed).

**Pendências antes de publicar:** confirmar com o consultor a "bolsa para o curso todo"/"60%" por escrito; confirmar o curso de IA (Inteligência Artificial 48 meses ou IA e Machine Learning 30 meses); valores da Cyber Week (ADS) ainda a definir.
