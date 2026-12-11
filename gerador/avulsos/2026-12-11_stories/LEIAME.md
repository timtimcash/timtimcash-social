# Stories animados com trilha (11/12/2026)

Pedido do dono em 11/12/2026: Stories animados, com som, numa programação. Feito no mesmo kit dos Reels
(`gerador/semanas/2026-11/kit/reelkit.py`) e com a mesma mesa de som das trilhas originais
(`gerador/avulsos/2026-11-21_dois-videos/som.py`, pela função `trilha` de
`gerador/avulsos/2026-11-30_crescimento-lote1/reels_janfev_som.py`, com tom e andamento por Story).

## Por que Stories
- Os 7 Trial Reels publicados de 01 a 09/12 alcançaram de 0 a 3 contas cada (Metricool, 11/12/2026): o Instagram quase não os
  mostrou a quem não segue a conta. O Reel da grade de 30/11 alcançou 8 contas, e no dia do Story de 21/10 a conta alcançou 54.
- Os Trial Reels que ainda estavam na fila (11, 15 e 17/12) viraram Stories em 11/12, com o mesmo vídeo; o segundo de 15/12
  (abertura B, igual ao primeiro) deu lugar ao Story novo de 18/12. A grade não muda e dezembro continua com 20 publicações.

## Formato: "Responda de cabeça" (13,5 s, 1080 × 1920, 30 fps, AAC a -14 LUFS)
1. 0 a 1,7 s: a pergunta grande em tinta, legível desde o primeiro quadro.
2. 1,7 a 4,4 s: duas respostas em cartões e a barra "Pense antes de ver a resposta".
3. 4,4 a 8,2 s: a certa fica verde, a outra apaga, e o número da conta sobe, com duas linhas de explicação.
4. 8,2 a 10,4 s: a lição em verde suave, com o exemplo ou a fonte.
5. 10,4 a 13,5 s: fechamento verde com o logotipo e o próximo passo (post do perfil, Calculadoras ou Link na bio).

Trilha: tiques que sobem até a resposta aparecer, sopro antes de cada troca de cena, sino quando a certa fica verde e quando o
número para, e o brinde do fim (o mesmo de todos os vídeos). Zona segura dos Stories: nada importante acima de 280 px nem abaixo
de 1600 px.

## Agenda (todos às 10h, em dias sem post de grade)
| Dia | Story | Fato e fonte |
|---|---|---|
| 11/12 sex | 4 perguntas antes de gastar o 13º (vídeo do Reel de 11/12) | ver `gerador/semanas/2026-12/dados/2026-12-11_*` |
| 15/12 ter | Meio a meio é justo? (vídeo do teste de 15/12, abertura A) | exemplo ilustrativo |
| 17/12 qui | Rendeu em euro, perdeu em reais (vídeo do Reel de 17/12) | PTAX de 15/10/2026 |
| 18/12 sex | 2ª parcela do 13º: maior ou menor? | Lei 4.749/1965, art. 1º; Lei 8.134/1990, art. 16; Decreto 3.048/1999, art. 214 |
| 05/01 ter | A escola pode pedir papel higiênico? (chama o post de 06/01) | Lei 12.886/2013; Procon-SP |
| 12/01 ter | 10% à vista ou 10x sem juros? (Calculadoras, aba Financiamento) | conta: 1,96% ao mês, 26,27% ao ano |
| 19/01 ter | IOF da remessa: 1,1% ou 3,5%? | Decreto 6.306/2007, art. 15-B, XXI e XXI-A (Decreto 12.499/2025), conferido em 11/12/2026 |
| 26/01 ter | R$ 2.000 em fevereiro: quanto por semana? (chama o post de 01/02) | calendário: 01/02/2027 é segunda e 28/02 é domingo |
| 02/02 ter | Carnaval é feriado nacional? (chama o post de 05/02) | Lei 9.093/1995; Lei 662/1949; Portaria MGI 11.460/2025 |
| 16/02 ter | Informe de rendimentos: até quando? (chama o post de 22/02) | IN RFB 2.060/2021, art. 3º |

Os de janeiro e fevereiro estão no Metricool como rascunho: os dois meses já têm 20 publicações, o limite do plano grátis
(publicações feitas pelo Metricool, Stories incluídos). Saem quando o dono escolher a rota: plano pago do Metricool (publicação
automática) ou aviso no celular dele para publicar pelo aplicativo (onde dá para pôr o adesivo de link).

Conferir antes de publicar: em 02/02, a portaria de 2027 dos pontos facultativos (o vídeo diz "regra de 2026"); em 19/01, se o
decreto do IOF mudou.

## Como refazer
```
python3 stories.py                  # todos (saida/<pasta>/story.mp4)
python3 stories.py 2027-01-19       # um
python3 dados.py                    # textos alternativos e agenda (agenda.json)
```
Copiar `saida/<pasta>/story.mp4` para `posts/<pasta>/story.mp4`.
