# Fevereiro de 2027 · fontes dos 20 posts

Planejados junto com janeiro e aprovados pelo dono em 21/10/2026, todos os 20: 10 carrosséis e 10 Reels, alternados, às 10h (horário de Brasília), com post em todo fim de semana (sábados 06, 13, 20 e 27). Sem post no Carnaval (08 e 09/02). Agendados no Metricool no mesmo dia, com a mídia do commit `efd3906`. A mídia que vai ao ar está em `posts/<pasta>/`; aqui ficam os dados, as telas e os roteiros. A pauta, os fatos conferidos e as notas dos dois meses estão em `../2027-01/`.

## O mês
O ano escolar numa conta (03/02), o Carnaval com envelope (05 e 10/02), o começo do Imposto de Renda (saúde e educação em 11/02, exterior em 19/02 e o informe de rendimentos em 22/02), dívidas (24/02) e o fechamento do mês com as contas de março (26 e 27/02). Recursos do site que estreiam no perfil: atalhos no computador (18/02), recategorizar de uma vez (20/02) e a meta de receita (23/02).

## O que tem aqui
- `dados/`: um arquivo por post, com legenda, texto alternativo, roteiro, justificativa, fontes e as telas usadas.
- `aprovacao_fevereiro_dados.py`: monta a página de aprovação do mês (as notas ficam em `../2027-01/aprovacao_notas.py`).
- `equipes/`: os roteiros, por equipe: `fa` e `fb` (carrosséis), `fr` e `fs` (Reels).
- `telas/<pasta>/`: telas reais do timtimcash numa conta fictícia (build `2026-10-19.5`), sem nenhum dado real.

## O que mudou na revisão, antes da aprovação
- Datas: dois pares trocaram de dia para os posts de exterior ficarem um em cada semana (Realizado, Previsto e Ambos em 17/02 e Lá fora na declaração em 19/02; Meta de receita em 23/02 e Nova remessa em 25/02).
- Contas separadas: a renda extra (23/02) e as três dívidas (24/02) usam uma conta só com o próprio exemplo, para não contradizer os números do mês nos outros posts.
- 13/02: o slide 5 trocou o Carnaval (já nos Reels de 05 e 10/02) pela volta da reserva ("Tirou da reserva? Não é receita.").
- 12/02: os quadros das tabelas foram aproximados para a leitura no celular, e o indicador "IOF pago R$ 0,00" das remessas em dólar ficou fora do recorte. Depois da aprovação, o texto alternativo do Reel perdeu duas descrições do movimento da câmera e ficou com 926 caracteres, abaixo do limite de 1.000 do Instagram.
- Fatos: uma revisão independente conferiu cada fato na fonte. Entraram a IN SRF 698/2006 (informe dos bancos), a exceção da conta-corrente sem rendimento na Lei 14.754/2023 (art. 2º, § 3º), "entra na base do imposto" e o achado de Gal e McShane (2012) como no artigo: fechar dívidas inteiras, qualquer que seja o valor.

## Números com data
- 01/02: o Carnaval como ponto facultativo no governo federal segue a Portaria MGI 11.460/2025, de 2026.
- 12/02: 2026 aparece em dólar, com "falta o câmbio de 31/12" em reais, até a PTAX do fim de 2026 sair.

Os dois são conferidos na tarefa agendada de 04/01/2027, com a mesma regra de janeiro: refeito, o post vai para a aprovação do dono; sem resposta até a véspera, fica o que está agendado (ver `../2027-01/LEIAME.md`).

### Para refazer
`python3 gerador/restaurar_pasta.py <pasta> janfev`, como em `../2027-01/LEIAME.md`.

## Premium (19/11/2026)
No lançamento do Premium, os posts ainda agendados que diziam "Gratuito para o controle financeiro" foram refeitos e aprovados pelo dono em 19/11/2026, e os que mostram recursos do Premium ganharam uma frase na legenda. O último slide de 01, 06, 11, 13, 17, 22, 24 e 26/02 trocou "Gratuito para o controle financeiro" por "No plano Grátis", com o texto alternativo junto (26/02: "Visão geral, Pendentes, Relatórios e Orçamentos, no plano Grátis"; o Diagnóstico do post é o de Relatórios, do Grátis). Nas legendas: "comece no plano Grátis" em 03, 05, 10 e 15/02 e "Remessas ao exterior são do timtimcash Premium." em 04, 12, 19 e 25/02. As trocas dos roteiros estão em `equipes/` e as de legenda e texto alternativo, em `dados/`; nas artes, só o último slide mudou.

## Telas no build 2026-12-14.4 (16/12/2026)
Cada tela dos posts de fevereiro foi fotografada de novo no build 2026-12-14.4, com a mesma conta, o mesmo relógio e a mesma janela.
Só mudou o que ficou diferente à vista; roteiro, tempos, capa e trilha dos Reels são os mesmos (trilha pela ordem antiga, `reels_janfev_som.faz`).
- 01/02: slide 6 (Pendentes com a conta antes da categoria e Agrupar por Data | Conta; convite do aviso por e-mail fechado em "Agora não"). Recorte em 490 px.
- 04/02: slide 5 (Rendimento ano a ano com "Em US$" e "Em R$"; recorte pelas linhas de 2023 e 2024). A planilha foi importada de novo na
  variante sem as remessas em dólar, pelo mesmo caminho; o menu do computador e a revisão ficaram iguais, pixel a pixel.
- 06/02: slide 5 (Nova transação: o seletor escreve "Impostos e taxas" e a Fixa anual diz "Repete todo ano até jan/2047 (20 anos)"). A regra da Simulação ficou igual.
- 11/02: slide 5 (as duas buscas, com a faixa "Você está em 2026" no topo e a busca ao lado do resumo).
- 13/02: slides 2 (o movimento de fevereiro em linhas; recorte em 640 px) e 4 (Transações sem "Agir sobre" entre o resumo e a busca). As duas Nova transação ficaram iguais.
- 19/02: sem mudança (Editar fechamentos e o cartão do euro iguais).
- 22/02: slide 6 (o cabeçalho de Transações com o resumo em linhas).
- 24/02: slide 6 (Pendentes na conta só com as 3 dívidas, refeita a partir de variantes.py: os nomes inteiros, a parcela num selo).
- 26/02: slides 2 a 6 (Visão geral em Ambos em linhas, Pendentes, Relatórios e Orçamentos). Recortes de Pendentes em 455 px.

Reels (vídeo inteiro renderizado de novo com as telas novas; a capa publicada ficou; trilha e volume iguais, perto de -14 LUFS):
- 03/02: "Top saídas" virou "Maiores despesas"; a câmera desce até Educação pela caixa nova.
- 05/02: a folha Editar transação abre 66 px mais abaixo e as linhas trazem a conta antes da categoria; câmera recalculada.
- 10/02: a busca fica ao lado do resumo e as linhas trazem a conta antes da categoria; câmera recalculada.
- 12/02: na página do computador os painéis desceram 28 px, o câmbio médio tem 4 casas e a tabela não tem mais "Investido há"; enquadramentos recalculados.
- 15/02: o cartão diz "Receitas", "Despesas" e "Guardou 19,7% da receita"; "Maiores despesas" com Alimentação (o Mercado entra ali);
  o Resumo mensal cabe na largura e o arraste saiu. Títulos: "Guardou 19,7% da receita." e "Para onde foi: Maiores despesas.".
- 20/02: o cenário da faxina foi refeito (os 9 Mercado da Vila de 2027 com "Sem categoria"). No build novo o Mercado é subcategoria de
  Alimentação: o depois mostra "Alimentação · 2 subcategorias R$ 5.090,00 27%" (9 categorias). Legenda e texto alternativo ajustados.
- 23/02: a conta separada só com a renda extra foi refeita; a folha de orçamentos tem "Nível: Nos grupos" e o total diz "1 grupo".
- 25/02: a folha da Nova remessa não troca a instituição ao trocar o Para: "Corretora no exterior" é digitada. Enviado e IOF ficaram mais altos.
- 27/02: janela de 390 × 1100 (a faixa "Você está em março de 2027" empurra a lista); linhas com a conta antes da categoria.

## Marca de 19/12/2026
O manual da marca de 19/12/2026 trocou o "a" do logotipo pelo de dois andares, o desenho padrão da Inter, e tirou as variantes cv11 e ss01
de todos os textos (`gerador/MARCA.md`). Os 20 posts ativos de fevereiro foram gerados de novo com o logotipo novo e a Inter sem variantes;
textos, telas, tempos e trilhas não mudaram (o áudio de cada Reel e Story é idêntico ao anterior).
- Carrosséis de 01, 04, 06, 11, 13, 19, 22, 24 e 26/02: as equipes fa e fb, sem mudança de conteúdo; só algumas linhas quebraram em outro ponto.
- Reels de 03, 05, 10, 12, 15, 20, 23, 25 e 27/02: vídeo e capa novos, trilha pela ordem antiga.
- Stories de 02 e 16/02: `../../avulsos/2026-12-11_stories/stories.py`.
- Os rascunhos de 17 e 18/02 ficaram como estavam.

## Revisão visual de 24/12/2026
Os posts ainda por publicar ganharam a moldura nova (`gerador/MARCA.md`): carrosséis, capas dos Reels, entrada e saída dos títulos nos vídeos e o formato dos Stories. Fatos, textos, datas e trilhas não mudaram.
