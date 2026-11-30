# Crescimento orgânico · primeiro lote (30/11/2026)

Pedido do dono em 30/11/2026: crescer no orgânico (engajamento, seguidores e cadastros), sem mídia paga, com voto de confiança para executar.

## O que é
- Três ideias em **Trial Reel** (vão primeiro só para quem não segue a conta), cada uma em duas aberturas: A abre com pergunta, B com afirmação e número. O miolo, a legenda e a trilha são iguais; as duas versões saem no mesmo dia, às 10h e às 10h30. Em 72 h, a que segurar mais gente nos 3 primeiros segundos e tiver mais envios e salvamentos é compartilhada com todos.
  - 01/12 · Salário caiu: a conta da semana (`r_salario.py`)
  - 08/12 · 10% à vista ou 10x sem juros? (`r_avista.py`), com o fecho nas Calculadoras do site: a aba Financiamento devolve o mesmo 1,96% ao mês (conferido em timtimcash.com/calculadoras em 30/11/2026)
  - 15/12 · Meio a meio ou pela renda? (`r_casal.py`)
- Dois carrosséis para salvar (`carrosseis.py`): 12/12 · Quanto dá para gastar por semana? (capa verde) e 18/12 · Meio a meio ou pela renda? (capa papel).
- `stories.py`: dois Stories com espaço para a enquete, que o dono publica pelo aplicativo.
- `dados.py`: legendas, textos alternativos e a agenda, como foram para o Metricool.

## Regra nova de conteúdo
O post entrega a conta inteira (a lista, o prazo, a decisão), sem exigir o site. O timtimcash entra no fim, de preferência pelas Calculadoras, que são grátis e sem cadastro.

## Fila de dezembro
Cada post novo entrou por atualização de um post de produto da fila, para o mês continuar com 20 publicações (limite do plano grátis do Metricool): saíram os Reels de 03, 06, 14, 22, 27 e 30/12 e os carrosséis de 12 e 18/12. Os carrosséis de 04/12 e 28/12 foram para 05/12 e 27/12, para todo fim de semana ter post. Sem os vencedores na grade, sobram duas capas iguais a 3 posts de distância (04 e 10/12; 28/12 e 06/01).

## Para refazer
`python3 r_salario.py A` (ou `B`), `python3 r_avista.py A`, `python3 r_casal.py A`, `python3 carrosseis.py` e `python3 stories.py`. Prévias de quadros: `REEL_PREVIA="0 2 5 9" python3 r_salario.py A`. A trilha é feita em código por `lote_comum.trilha`, com os instrumentos de `gerador/avulsos/2026-11-21_dois-videos/som.py`, em -14 LUFS.
