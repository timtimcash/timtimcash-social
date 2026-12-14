# Novidades do site de 13/12/2026 no Instagram (14/12/2026)

Pedido do dono em 14/12/2026, 15h30, com o build 2026-12-14.4: atualizar os posts que precisam e destacar na programação as duas
funcionalidades novas, a importação da fatura do cartão em PDF e a Inflação pessoal.

## O que entrou na programação
- 16/12/2026 · carrossel "Sua inflação não é a do IPCA" refeito com a Inflação pessoal (slides 1 e 4 com a cesta de 12 meses do
  exemplo; 5 e 6 com telas reais novas; fechamento na Inflação pessoal, do Premium). Gerador: `gerador/semanas/2026-12/equipes/dc2/posts.py`.
- 17/12/2026 · Story "Fatura do cartão em PDF" (22 s, com trilha), no lugar do Story "Dólar e euro". Vídeo: `posts/2026-12-17_story-fatura-em-pdf/story.mp4`.
- 07/01/2027 · o mesmo vídeo como Reel da grade, no lugar de "Lance em 5 segundos", com capa verde suave (a mesma cor do post que
  saiu, para a regra das capas continuar valendo). `posts/2027-01-07_reel-fatura-em-pdf/`.

## Como refazer
- `python3 fatura_pdf.py` grava `saida/2026-12-17_story-fatura-em-pdf/reel.mp4` e `capa.jpg` (copiar para as duas pastas de posts).
- `python3 dados.py` confere os textos e grava `agenda.json`.
- Telas reais em `telas/fatura/` (build 2026-12-14.4, celular, relógio em 17/12/2026 10:00). A conta de exemplo ganhou, só nessas
  capturas, um cartão de crédito (fecha dia 3, vence dia 10), e a fatura importada é um PDF fictício, com emissor e lojas
  inventados (R$ 1.947,05 em 10 compras de novembro e o pagamento da fatura anterior). O PDF e o roteiro de captura ficam fora do
  repositório, com a ferramenta de capturas.

## Fatos (da própria tela do site, build 2026-12-14.4)
- Aba Fatura da janela Importar: "o PDF da fatura, de qualquer banco"; "O pagamento da fatura fica de fora, para não contar duas
  vezes"; "O PDF é lido aqui, no seu aparelho: o arquivo não é enviado. Se tiver senha, ela é pedida na hora e não é guardada".
- Revisão: "11 lançamentos lidos do PDF, em 1 página. A soma das compras e dos estornos, R$ 1.947,05, confere com o total impresso na fatura."
- Plano: importar é do Grátis com uma importação por mês; sem limite no Premium. A Inflação pessoal é do Premium.
- Inflação pessoal: índices do IBGE pelas séries do Banco Central (SGS 433 e 1635 a 1643), carregados pela função calc_inflacao do
  banco do site; na tela, a alta de cada grupo é a soma dos meses publicados e pode diferir em centésimos da divulgada pelo IBGE.
