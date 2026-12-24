# Janeiro de 2027 · fontes dos 20 posts

Planejados junto com fevereiro e aprovados pelo dono em 21/10/2026, todos os 20: 10 carrosséis e 10 Reels, alternados, às 10h (horário de Brasília), com post em todo fim de semana (sábados 02, 16, 23 e 30 e domingo 10). Sem post em 1º/01. Agendados no Metricool no mesmo dia, com a mídia do commit `efd3906`. A mídia que vai ao ar está em `posts/<pasta>/`; aqui ficam os dados, as telas e os roteiros. A pauta, os fatos conferidos e as notas dos dois meses ficam nesta pasta.

## A campanha
"Comece 2027 organizado": o post de 02/01 apresenta 4 passos, um por post, com o selo numerado da série (04, 10, 14 e 18/01: o retrato, o caminho, os limites e a rota), e a revisão de sábado (30/01) fecha a série. Em volta, posts para quem começa agora e os temas da época: material escolar (06/01), IPVA (13/01) e o fechamento de 2026 lá fora (29/01).

## O que tem aqui
- `dados/`: um arquivo por post, com legenda, texto alternativo, roteiro, justificativa, fontes e as telas usadas.
- `aprovacao_janeiro_dados.py` e `aprovacao_notas.py`: montam a página de aprovação do mês, com o calendário, a grade e as notas enviadas ao dono.
- `PAUTA.md`, `FATOS.md` e `FATOS_2.md`: a pauta dos dois meses e os fatos oficiais, conferidos na fonte, com as "Notas do revisor" que os posts seguem.
- `equipes/`: os roteiros, por equipe: `ja` e `jb` (carrosséis), `jr` e `js` (Reels). O selo da série está em `ja/selo_comece2027.py`.
- `revisao/`: `conferir.py` (fundo de cada capa, hashtags, palavras proibidas, duração dos Reels e folhas de contato) e `grade_final.py` (os fundos das capas e as regras da grade).
- `telas/<pasta>/`: telas reais do timtimcash numa conta fictícia (build `2026-10-19.5`), sem nenhum dado real.

## O que mudou na revisão, antes da aprovação
- Datas: quatro carrosséis trocaram de dia para separar os temas na grade (remessas por ano em 11/01, o que se repete em 16/01, categorias em 27/01 e o fechamento de 2026 em 29/01). Os três de exterior ficam um em cada semana.
- Conta: a partir de 29/01, a conta fictícia tem o saldo de 31/12/2026 informado em "Editar fechamentos" (US$ 13.380 e € 2.014), com o câmbio vazio, como ensina o post de 29/01.
- Fatos: uma revisão independente conferiu cada fato na fonte. Entraram, entre outros: a mediana de 66 dias vale para os 39 participantes que o modelo descreveu bem (Lally e colegas, 2010); a pesquisa do Procon-SP foi divulgada em janeiro de 2026, com preços de dezembro de 2025; e a exceção das apostilas vale para a loja e para a marca.
- 08/01: "Daqui a 66 dias: 15 de março." (contando hoje como dia 1, o dia 66 seria 14/03).

## Números com data
- 13/01 (IPVA): regra de São Paulo de 2026 (Decreto 70.087/2025) e a Selic de 13,75% fixada pelo Copom em 16/09/2026. As constantes `REGRA` e `SELIC` ficam no topo de `equipes/jr/reel_13.py`.
- 06/01 (material escolar): pesquisa de preços divulgada pelo Procon-SP em janeiro de 2026.
- 29/01 (fechamento de 2026 lá fora): mostra 2026 só em dólar, porque a PTAX do fim de 2026 só existe a partir do fechamento de 30/12/2026. Em 31/12/2025, o Banco Central divulgou às 10h um boletim com as mesmas taxas do dólar de 30/12 e as outras moedas calculadas naquela manhã (InfoMoney, 24/11/2025): o euro do último boletim pode ser outro.

Combinado com o dono em 21/10/2026, quando ele aprovou e mandou agendar os 40 posts: quando saírem os números novos, os posts são refeitos e vão para a aprovação dele; sem resposta até a véspera, fica o que está agendado. Duas tarefas agendadas fazem a conferência: em 11/12/2026, o decreto do IPVA 2027 de São Paulo e a Selic da reunião do Copom de 08 e 09/12 (13/01); em 04/01/2027, a PTAX de compra do último boletim de 2026 (slides 5 e 6 de 29/01 e o Reel de 12/02), a pesquisa de preços de material escolar do Procon-SP (06/01; a de 2026 saiu em 02/01/2026) e a portaria do ponto facultativo de 2027 (01/02).

### Para refazer
1. `python3 gerador/restaurar_pasta.py <pasta> janfev` remonta a pasta de trabalho a partir deste repositório.
2. Mude os números no roteiro do post e nos `dados/`, rode `python3 revisao/conferir.py` e monte a página de aprovação.
3. Telas novas precisam da cópia local do site e da conta fictícia, que ficam fora deste repositório público.

## Premium (19/11/2026)
No lançamento do Premium, os posts ainda agendados que diziam "Gratuito para o controle financeiro" foram refeitos e aprovados pelo dono em 19/11/2026, e os que mostram recursos do Premium ganharam uma frase na legenda. O último slide de 02, 06, 08, 14, 16, 20, 22 e 27/01 trocou "Gratuito para o controle financeiro" por "No plano Grátis" (02 e 22/01: "No plano Grátis do timtimcash"), com o texto alternativo junto, e o Reel de 30/01 ganhou a cena final nova (de 18,97 s ao fim; o resto do vídeo é igual, quadro a quadro). Nas legendas: "comece no plano Grátis" em 02, 04, 07, 10, 15, 20 e 30/01; o limite de 3 orçamentos e 3 metas do Grátis em 14/01; os 12 meses de Relatórios do Grátis em 16 e 23/01 (o ano de 2026 inteiro é do Premium a partir de janeiro de 2027); "Tudo isso está no plano Grátis." em 22/01; Remessas do Premium em 04, 11, 21 e 29/01 e Comparar do Premium em 28/01. O Diagnóstico de 20/01 é o de Relatórios, do Grátis. As trocas dos roteiros estão em `equipes/` e as de legenda e texto alternativo, em `dados/`; nas artes, só o último slide mudou.

## Telas no build 2026-12-14.4 (16/12/2026)
Cada tela dos posts de 11 a 30/01 foi fotografada de novo no build 2026-12-14.4, com a mesma conta, o mesmo relógio e a mesma janela.
Só mudou o que ficou diferente à vista; roteiro, tempos, capa e trilha dos Reels são os mesmos (trilha pela ordem antiga, `reels_janfev_som.faz`).
- 11/01: sem mudança (a tabela Por ano e os quatro números do euro estão iguais).
- 13/01 (Reel): Pendentes no visual novo (conta antes da categoria); o convite do aviso por e-mail fechado em "Agora não". A câmera começa no painel A vencer.
- 14/01: slides 2, 3 e 5 (Orçamentos: ícone de Alimentação, lápis e lixeira, e a sugestão).
- 16/01: slides 2, 3 e 4 (Recorrentes vs pontuais; o balão do gráfico some depois do toque). Recorte da lista de janeiro em 660 px.
- 18/01 (Reel): as cinco telas da Simulação futura (lista de cenários com "R$ 14,4 mil abaixo da base" e o eixo do gráfico na horizontal).
- 20/01: slides 2 e 6. A Visão geral não tem mais os três cartõezinhos; os recortes passam a ser as linhas de Movimento de janeiro
  (com "1º mês" antes e a variação contra a média depois). A conta de quem começou em 02/01 foi refeita (o gerador de outubro não foi
  guardado): as 4 contas com o saldo de 31/12/2026 e os lançamentos de 2027; depois, as 90 linhas da Conta corrente de out a dez/2026
  e o saldo ajustado ao extrato. Os números conferem com os de outubro.
- 21/01 (Reel): as quatro telas de Remessas (a tabela rolada para baixo, com a ilha do topo recolhida).
- 22/01: slides 2 (cópias em KB) e 6 (Ocultar valores). Restaurar e o aviso dos 30 minutos ficaram iguais.
- 29/01: slides 3 e 5 (Rendimento ano a ano com "Em US$" e "Em R$"); recortes em 640 px.
- 30/01 (Reel): as cinco telas; em fevereiro, Pendentes tem a faixa "Você está em fevereiro de 2027", e a câmera centra no salário e no dia 10.

## Marca de 19/12/2026
O manual da marca de 19/12/2026 trocou o "a" do logotipo pelo de dois andares, o desenho padrão da Inter, e tirou as variantes cv11 e ss01
de todos os textos (`gerador/MARCA.md`). Os 20 posts ativos de janeiro foram gerados de novo com o logotipo novo e a Inter sem variantes;
textos, telas, tempos e trilhas não mudaram (o áudio de cada Reel e Story é idêntico ao anterior).
- Carrosséis de 02, 06, 08, 11, 14, 16, 20, 22 e 29/01: as equipes ja e jb, sem mudança de conteúdo; só algumas linhas quebraram em outro ponto.
- Reels de 04, 07, 10, 13, 18, 21 e 30/01: vídeo e capa novos, trilha pela ordem antiga. No de 07/01 o fechamento ganhou uma quebra
  fixa ("Lance na hora." numa linha, "Transações no timtimcash." na outra), como no aprovado.
- Reel de 23/01 (Inflação pessoal): `../../avulsos/2026-12-14_novidades/inflacao_pessoal.py`, mesma trilha.
- Stories de 05, 12 e 26/01: `../../avulsos/2026-12-11_stories/stories.py`. O Story de `2027-01-19_story-iof-da-remessa` (que sai em 09/03) também.
- Os rascunhos de 15, 27 e 28/01 ficaram como estavam.

## Revisão visual de 24/12/2026
Os posts ainda por publicar ganharam a moldura nova (`gerador/MARCA.md`): carrosséis, capas dos Reels, entrada e saída dos títulos nos vídeos e o formato dos Stories. Fatos, textos, datas e trilhas não mudaram.
