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

## Revisão da fila de dezembro (30/11/2026, à tarde)
Pedido do dono: rever os posts programados e mudar o que for preciso para gerar mais engajamento.

- **Legendas (os 20 posts do mês)**: cada uma fecha com um convite só, o que cabe no assunto: uma pergunta de verdade (comentário), "salve" (folha para preencher, calendário) ou "envie para" (05/12, 08/12, 15/12 e 23/12). Onde a conta cabe, a legenda leva às Calculadoras do site: Financiamento (10/12), Corrigir valor (16/12) e Aplicação mensal (21/12).
- **Reels de 09, 11 e 17/12**: viraram **Trial Reel** (vão primeiro só para quem não segue a conta), com um gancho de 1,5 s na frente, em tinta, com a frase inteira desde o primeiro quadro, e trilha original. O vídeo aprovado entra inteiro depois do gancho. Ganchos: "US$ 12.000 enviados. Quanto rendeu?", "Antes de gastar o 13º, 4 perguntas." e "Rendeu em euro. Perdeu em reais.".
- **Reel de 20/12**: continua na grade e ganhou trilha (era mudo).
- **Carrossel de 02/12**: a capa troca o título pela promessa ("4 datas de dezembro que mexem no seu dinheiro."), e o selo do slide 2 diz o dia certo do post seguinte (sábado, 05/12).
- **Grade**: com os três Reels fora da grade, o carrossel "Meio a meio ou pela renda?" foi de 18/12 para 12/12 e o "Quanto dá para gastar por semana?" de 12/12 para 13/12. Assim nenhuma capa de dezembro repete o fundo da vizinha nem o da que fica 3 posts adiante, e os dois verdes ficam em semanas diferentes (13 e 20/12). Sobra só o par 27/12 e 06/01, que já existia.
- **Horário**: 10h continua. É a hora de maior atividade dos seguidores em todos os dias da semana, pelos dados do Metricool da própria conta.

### Onde estão as mudanças
- `dez_v2.py`: os textos (convites, aberturas, textos alternativos dos Reels). Cada arquivo de `gerador/semanas/2026-12/dados/` chama `aplicar` no fim; quem refizer um post com números novos mexe no POST e o convite entra sozinho.
- `reels_dez_v2.py`: põe o gancho e a trilha. A base é o vídeo sem gancho (por padrão, o do commit 2d2d3e1). Para um vídeo refeito: `BASE_11=/caminho/reel.mp4 python3 reels_dez_v2.py 11`. Nunca use como base o reel.mp4 que já tem gancho.
- `dados.py`: as legendas dos posts do primeiro lote, com os convites novos, e as datas novas dos dois carrosséis.

### O que o Metricool não faz
O campo de compartilhar o Trial Reel sozinho quando ele vai bem (`shareTrialAutomatically`) é aceito no envio, mas volta desligado. Compartilhar com todos continua sendo um toque do dono no aplicativo do Instagram, depois de 72 h, no Trial Reel que for melhor.

## Janeiro e fevereiro: convites nas legendas (01/12/2026)
- `janfev_v2.py`: 35 das 40 legendas ganharam um convite só no fim (pergunta, "salve" ou "envie para"), antes das linhas de plano, tela e fontes. Os 5 posts que já tinham convite (02, 04, 06, 10 e 27/01) ficaram como estavam.
- Calculadoras do site onde a conta cabe: 16/01, 06/02 e 13/02 (Aplicação mensal) e 24/02 (Financiamento). O Reel de 13/01 (IPVA) ficou sem Calculadoras de propósito: o IPVA parcelado começa no mesmo mês do pagamento à vista, e a aba Financiamento supõe a 1ª parcela um mês depois, o que daria outra taxa.
- Cada arquivo de `gerador/semanas/2027-01/dados/` e `2027-02/dados/` com convite chama `aplicar` no fim, como em dezembro.
- Metricool em 01/12: os 17 carrosséis com convite foram atualizados e conferidos. Os 18 Reels com convite ainda estão com a legenda antiga no Metricool: sobem junto com o gancho e a trilha, depois do resultado dos Trial Reels de dezembro (04/12).
- As datas citadas dentro dos posts de janeiro e fevereiro (por exemplo, "Domingo, 10/01, vem o passo 2") foram conferidas: nenhum post desses meses mudou de dia.

## Som nos 20 Reels de janeiro e fevereiro (02/12/2026)
Pedido do dono em 02/12/2026: melhorar o que desse nos posts programados, com carta branca.
- `reels_janfev_som.py`: os 20 Reels eram mudos (faixa de áudio em silêncio) e ganharam trilha original. A imagem não muda: só o áudio é trocado. Estes Reels já abrem com a pergunta grande no primeiro quadro, então não levam cartão de gancho.
- A trilha acompanha cada vídeo: as trocas de cena são achadas no próprio vídeo e ganham um sopro antes e um sino depois; o fechamento verde vem do `FIM` do roteiro. Cada Reel tem tom e andamento próprios, para os 20 não soarem iguais; o brinde do fim é o mesmo em todos. Volume em -14 LUFS.
- Quem refizer um vídeo (IPVA de 13/01, PTAX de 12/02) roda de novo `python3 reels_janfev_som.py 01-13` depois de pôr o vídeo novo em `posts/<pasta>/reel.mp4`.
- O texto alternativo dos 20 passa a dizer "com trilha instrumental" (`janfev_v2.alt_com_trilha`).
- Carrossel de 01/02: a capa trocou "Fevereiro do seu dinheiro." por "4 datas de fevereiro que mexem no seu dinheiro.", como a de 02/12.
- No Metricool, os 20 Reels subiram com o vídeo novo, a legenda com o convite e o texto alternativo novo.

