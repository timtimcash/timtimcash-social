# Novidades do site de 13/12/2026 no Instagram (14/12/2026)

Pedido do dono em 14/12/2026, 15h30, com o build 2026-12-14.4: atualizar os posts que precisam e destacar na programação as duas
funcionalidades novas, a importação da fatura do cartão em PDF e a Inflação pessoal.

## 14/12/2026, 16h12: publicado na hora
O dono aprovou e pediu a fatura em PDF publicada logo. O vídeo saiu como Reel da grade em 14/12, 16h25, com capa tinta
(`SO_CAPA=tinta python3 fatura_pdf.py`; `posts/2026-12-14_reel-fatura-em-pdf/`), no lugar do Story de 17/12. Pela regra das capas,
16/12 passou a verde suave e o Reel de 20/12 a tinta. O Reel de 07/01 voltou a ser "Lance em 5 segundos".

## O que entrou na programação (antes da publicação na hora)
- 16/12/2026 · carrossel "Sua inflação não é a do IPCA" refeito com a Inflação pessoal (slides 1 e 4 com a cesta de 12 meses do
  exemplo; 5 e 6 com telas reais novas; fechamento na Inflação pessoal, do Premium). Gerador: `gerador/semanas/2026-12/equipes/dc2/posts.py`.
- 17/12/2026 · Story "Fatura do cartão em PDF" (22 s, com trilha), no lugar do Story "Dólar e euro". Vídeo: `posts/2026-12-17_story-fatura-em-pdf/story.mp4`.
- 07/01/2027 · o mesmo vídeo como Reel da grade, no lugar de "Lance em 5 segundos", com capa verde suave (a mesma cor do post que
  saiu, para a regra das capas continuar valendo). `posts/2027-01-07_reel-fatura-em-pdf/`.

- 23/01/2027 · Reel "Inflação pessoal" (22 s, com trilha), no lugar de "O seu 2026 numa cascata", com capa tinta (a mesma cor).
  Os números saem da tela (caixas.json): hoje, 12 meses até novembro de 2026 (5,17% no exemplo, contra 4,82% do IPCA).
  **Refazer em 12/01/2027**, quando sai o IPCA de dezembro de 2026 (IBGE): buscar o calc_inflacao novo do banco do site para a
  ferramenta de capturas, fotografar de novo (relógio em 23/01/2027) e rodar `python3 inflacao_pessoal.py`; com dezembro, a janela
  "12 meses" vira janeiro a dezembro de 2026 e os textos dizem "em 2026". Depois, `python3 dados.py`, copiar reel.mp4 e capa.jpg
  para `posts/2027-01-23_reel-inflacao-pessoal/` e atualizar o post no Metricool.
- 20/01/2027 · carrossel "Traga 3 meses do passado": o slide 3 passou a mostrar as três abas de Importar (Planilha, Extrato e
  Fatura) e três caminhos (extrato .ofx, fatura em PDF, planilha); a legenda cita a fatura em PDF.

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
