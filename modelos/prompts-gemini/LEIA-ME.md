# Como trabalhar com prompts de imagem para o Gemini

Pedido do dono (23/12/2026): **sempre que for preciso gerar imagens no Gemini, trabalhar assim.**
Exemplo de referência: `exemplo-prompts-de-imagens.zip` (página com 44 prompts, feita para o Inspirar Inglês).

## O fluxo
1. O Claude escreve todos os prompts e entrega **uma página única** (não uma lista no chat).
2. O dono gera as imagens no Gemini **aos poucos, conforme tem tempo**, e manda na conversa.
3. O Claude confere cada imagem, diz se está **ok ou o que refazer**, e trata a aprovada (recorte, fundo).
4. O dono acompanha pela página o que está pronto e o que falta.

## O que a página tem
- Topo fixo com "X de N prontas", barra de progresso e filtro "Só as que faltam".
- "Como fazer" em 4 passos: copiar e colar, anexar a referência, conferir e baixar, enviar na conversa.
- Prompts em grupos, na ordem de produção: **a referência (mascote) primeiro**, o ícone por último.
- Em cada cartão: miniatura do desenho atual, título, para que serve, **nome do arquivo**, formato,
  aviso amarelo do que anexar, prompt em inglês, botões "Copiar prompt" e "Copiar nome", caixa "Pronta".

## Como são os prompts
- Cada um se basta sozinho (uma conversa nova por imagem) e repete estilo e paleta.
- Personagens têm nome e descrição fixos; a imagem de referência vai anexada.
- Fundo magenta liso (#FF00FF), sem sombra nem chão, quando a figura for recortada depois.

## Atenção
- A caixa "Pronta" fica gravada só no navegador do dono: o Claude não a vê nem a marca. Ao conferir
  as imagens, dizer na conversa quais foram aprovadas.
