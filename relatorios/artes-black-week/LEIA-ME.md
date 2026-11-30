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

## Campanhas e prazos (decisão do Júnior, 30/11 — datas confirmadas por ele, sem depender do consultor)
| Campanha | Prazo na arte | Cursos | Preço | Palavra-chave |
|---|---|---|---|---|
| **Black Week** | "PRORROGADA" (sem data) | Só **Pedagogia** e **Administração** | Pedagogia R$ 196,92 · Administração R$ 191,16 | PROFESSOR · GESTÃO |
| **Cyber Week** | "de 1º a 14 de dezembro" | Só **tecnologia**, principalmente Análise e Desenvolvimento de Sistemas; outros a confirmar (Júnior) | ADS: R$ 238,95 (a confirmar com a nota/desconto) | TECNOLOGIA |

Artes específicas por campanha, sempre no padrão visual das peças aprovadas (logo oficial, foto redonda, preço grande com "de" riscado, botão coral com a palavra-chave, botão azul com o WhatsApp, rodapé). Stories com preço saem por `ferramentas/stories-preco/` (editar `gerar.py`). A nota do desconto precisa ser reescrita para a Black Week/Cyber Week (Júnior vai confirmar).
