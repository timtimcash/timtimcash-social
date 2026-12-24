# Março e abril de 2027 · fontes dos 40 posts

Pauta aprovada pelo dono em 16/12/2026 (`PAUTA.md`), com o pedido de pelo menos 1 ou 2 posts por semana sobre uma funcionalidade do site e, vez ou outra, um post do Premium. Os posts prontos foram aprovados no mesmo dia, os 40, e agendados no Metricool com a mídia do commit `d9889f1`. São 20 publicações por mês, o limite do plano grátis do Metricool: 8 carrosséis, 8 Reels (7 em março) e 4 Stories (5 em março), todas às 10h (horário de Brasília). Carrossel e Reel se alternam, todo fim de semana tem post na grade e os Stories saem às terças. Sem post em 26/03, 28/03 e 21/04.

## O que tem aqui
- `PAUTA.md` e `pauta_itens.py`: a pauta dos dois meses, como foi aprovada.
- `FATOS.md`: os fatos de cada post, com a fonte.
- `ger/`: os geradores.
  - `pecas.py`: peças dos carrosséis (1080 x 1350), por cima do kit de `../2026-11/kit/carrossel.py`.
  - `mar_a.py`, `mar_b.py`, `mar_c.py`, `abr_a.py`, `abr_c.py`: os 16 carrosséis. `python3 ger/mar_a.py [pasta]`.
  - `reel_motor.py`: motor dos Reels (1080 x 1920, 30 fps), em que cada vídeo é um roteiro em dados; a trilha é a dos Reels de janeiro e fevereiro, a -14 LUFS. `mar_reels.py` e `abr_reels.py`: os 15 roteiros.
  - `stories_ma.py`: os 8 Stories novos, no formato "Responda de cabeça" de `../../avulsos/2026-12-11_stories/`. O Story de 09/03 (IOF da remessa) é o de `posts/2027-01-19_story-iof-da-remessa/`.
  - `dados_mar.py` e `dados_abr.py`: legenda, texto alternativo, fontes e notas de cada post, e a conferência de tamanhos (`python3 ger/dados_abr.py`).
  - `aprovacao_mar.py` (com `MARABR_MES=mar` ou `abr`) e `publicavel.py`: a página de aprovação de cada mês, montada por `gerador/aprovacao.py`.
  - `agenda_metricool.py`: o conteúdo de cada post para o Metricool, a partir dos dados.
- `telas/<pasta>/`: telas reais do timtimcash (build `2026-12-14.4`) numa conta fictícia, sem nenhum dado real, com `caixas.json` (posição de cada elemento, em px CSS; a foto tem escala 3). Três posts usam uma cópia da conta: com um cartão de crédito (12/04), só com euro (16/04) e no plano Grátis (a tela Planos de 22/04).
- `metricool_ids.json`: id e uuid de cada publicação no dia do agendamento. O id muda a cada atualização; o uuid não.

Os geradores escrevem em `saida/` e `trabalho/`, ao lado de `ger/`, que não entram no repositório. A mídia que vai ao ar está em `posts/<pasta>/`. A ferramenta que fotografa as telas e a conta fictícia ficam fora do repositório.

## O que mudou em relação à pauta
- 19/03: "O que vence esta semana?" virou "O que ainda vence este mês?" (19/03 é uma sexta-feira).
- 01/04: as três frases do "Verdade ou mentira" são as que têm resposta direta na lei (cadastro negativo, rotativo e o imposto de quem ganha até R$ 5 mil).
- 09/04: a segunda edição da Inflação pessoal fala do reajuste que empata.
- 12/04: "até 40 dias" virou 36 dias, o número do cartão de exemplo (fecha no dia 3, vence no dia 10).
- 22/04: 8 imagens em vez de 7; cada tela do Premium tem um slide e o preço ficou num slide próprio.
- 30/04: a quarta data de maio é a declaração anual do MEI (31/05), no lugar do feriado.
- 11/04: a regra do câmbio do dia do gasto é citada pela norma em vigor, a Resolução BCB 277/2022 (a Circular 3.918/2018 é a origem).
- 21/03: conferido de novo na fonte a pedido do dono, na aprovação. O caso 3 cita a pergunta 171 do Perguntas e Respostas IRPF 2026 e o caso 4 diz que, na venda, o câmbio entra no ganho.

## Números com data
Três posts afirmam um número que ainda não existia em 16/12/2026 e por isso estão no Metricool como rascunho, com tudo carregado. São regravados e ativados no dia em que o número sair; se isso não acontecer, não são publicados.
- 12/03, Reel "IPCA de fevereiro": a tela tem o IPCA até novembro de 2026. Refazer no dia da divulgação do IBGE.
- 03/04, carrossel "Lá fora ou CDI": o CDI vai até 14/12/2026 e o câmbio é o de 15/12/2026. Refazer em 01/04/2027, com o CDI e o dólar de 31/03.
- 09/04, Reel "IPCA de março": como o de 12/03.

Os demais usam números de exemplo ou dizem o período a que se referem, e são conferidos quando o dado novo sair, com a mesma regra dos outros meses (refeito, o post vai para a aprovação do dono; sem resposta até a véspera, fica o que está agendado):
- 02/03 (Story) e 03/03 (Reel), R$ 100 de 2017: IPCA até novembro de 2026; refazer com o IPCA de dezembro, em janeiro.
- 07/03, Reel de 2026 em dólar e em reais: o câmbio de fim de 2026 é o de 15/12; refazer com a PTAX de 31/12/2026.
- 24/03, 05/04, 07/04, 14/04, 19/04, 28/04 e 30/04: regras do IR de 2026; conferir com as de 2027, que a Receita publica em março (em 2026, no dia 16).
- 27/03 (Reel) e 30/03 (Story): tetos da CMED de 2026; o de 2027 sai no fim de março.
- 16/04, 18/04 e 22/04: euro de 15/12/2026, IPCA até novembro de 2026 e preço do Premium de dezembro de 2026.

## Marca de 19/12/2026
O manual da marca de 19/12/2026 trocou o "a" do logotipo pelo de dois andares, o desenho padrão da Inter, e tirou as variantes cv11 e ss01
de todos os textos (`gerador/MARCA.md`). Os 40 posts de março e abril (os rascunhos de 12/03, 03/04 e 09/04 também) foram gerados de novo
pelos mesmos geradores; textos, telas, tempos e trilhas não mudaram (o áudio de cada Reel e Story é idêntico ao anterior).
- Três títulos ganharam uma quebra fixa para manter a composição aprovada: 13/03, slide 6 ("Desconto no Pix pode." / "Escondido, não.");
  31/03, capa ("Trimestre" / "fechado. 3 telas" / "para ler o seu" / "começo de ano."); 11/04, slide 5 ("A taxa do cartão" / "não é a do noticiário.").
- O Story de 09/03 é o de `posts/2027-01-19_story-iof-da-remessa/`, refeito com os de janeiro.

## Revisão visual de 24/12/2026
A pedido do dono, todos os posts agendados de 27/12/2026 a 30/04/2027 ganharam a moldura nova (`gerador/MARCA.md`). Fatos, textos, datas e trilhas não mudaram.
- Capas redesenhadas: 13/03 ("Comprou online? 5 direitos seus."), 14/04 (o apartamento do erro 1), 17/03 (as duas folhas que precisam bater), 22/04 e 31/03 (telas reais no lugar dos ícones).
- Títulos menores nas capas dos Reels de 01/04 e 09/04; quebras de linha acertadas nas outras.
- Reels: a janela da tela real passou de 780 para 900 px. Stories: logotipo no gancho, que alterna tinta, verde e verde-claro, e texto no maior corpo que cabe.
- `REEL_CAPA=1` grava só a capa; `REEL_PREVIA=auto` grava os quadros de conferência; `REEL_SOM_PRONTO=<posts>` reaproveita a trilha que já está no post.
