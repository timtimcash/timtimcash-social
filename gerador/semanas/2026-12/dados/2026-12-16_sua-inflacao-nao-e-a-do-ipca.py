# -*- coding: utf-8 -*-
"""Quarta 16/12/2026 · carrossel "Sua inflação não é a do IPCA" (educação com produto, capa papel).
Artes: saida/2026-12-16_sua-inflacao-nao-e-a-do-ipca/01.jpg a 07.jpg, geradas por equipes/dc2/posts.py (contas por assert).
Tela real nova em saida/2026-12-16_sua-inflacao-nao-e-a-do-ipca/telas/, capturada por equipes/dc2/captura.py na conta de N/base_app
(build 2026-10-16.1), sem mudar nada: Relatórios no celular, relógio em 16/12/2026, seta "Anterior" até Novembro 2026.
Fatos pesquisados pela equipe dc2 em 16/10/2026 (fontes oficiais, IBGE), o último mês divulgado é setembro de 2026:
- peso mensal de cada grupo em setembro de 2026 (SIDRA, quadro do IPCA Brasil): Alimentação e bebidas 21,5090%; Habitação 15,2611%;
  Artigos de residência 3,4843%; Vestuário 4,6171%; Transportes 20,1607%; Saúde e cuidados pessoais 13,8408%; Despesas pessoais 10,4075%;
  Educação 6,2085%; Comunicação 4,5111% (nos slides, com uma casa);
- variação em 12 meses até setembro de 2026 (Indicadores IBGE, IPCA setembro de 2026, p. 15): índice 4,58%; Alimentação 4,66%;
  Habitação 4,22%; Artigos de residência 2,08%; Vestuário 3,34%; Transportes 3,94%; Saúde 5,75%; Despesas pessoais 5,90%;
  Educação 5,95%; Comunicação 2,79% (Cursos regulares 6,75%, não usado);
- IBGE Explica: "o seu índice pessoal de inflação pode ser maior ou menor do que o IPCA".
Pesos do exemplo: despesas de novembro de 2026 (R$ 9.149,40) na tela real; Alimentação = Mercado (R$ 1.844,90) + Bares e restaurantes
(R$ 928,60) = 30,3%; Habitação = Casa (aluguel e luz, R$ 2.501,80) = 27,3%; Educação 15,8%; Transportes 13,2%; Saúde 1,4%;
outros (compras, lazer e assinaturas) 11,9%. Educação: 15,85% ÷ 6,2085% = 2,55, "duas vezes e meia". O post não calcula uma
"inflação pessoal" (o site não calcula).
Refeito em 14/12/2026 com a Inflação pessoal (build 2026-12-14.4, publicada em 13/12/2026): a cesta do exemplo passou a ser a
dos 12 meses de dezembro de 2025 a novembro de 2026 (gastos de consumo, R$ 99.645,80), lida na tela Inflação pessoal do celular
(relógio em 16/12/2026), e os slides 5 a 7 mostram a tela nova. Na tela, a alta de cada grupo é a soma dos meses publicados (séries
do Banco Central) e difere em centésimos da do caderno do IBGE (Habitação 3,80% na tela, 3,79% no caderno); a nota do slide 6 diz isso.
Refeito em 12/12/2026 com o IPCA de novembro de 2026 (pesos do SIDRA; 12 meses do caderno Indicadores IBGE de novembro).
Atenção do revisor (já feito): o IPCA de novembro sai por volta de 10/12/2026, antes da publicação; se quiser, troque os números de setembro
pelos do mês mais recente (os pesos mudam pouco; as variações em 12 meses mudam)."""

POST = {
    "pasta": "2026-12-16_sua-inflacao-nao-e-a-do-ipca",
    "tipo": "carrossel",
    "plataforma": "Instagram",
    "formato": "Carrossel de 7 imagens no feed (1080 × 1350, 4:5)",
    "formato_curto": "Carrossel de 7 imagens",
    "tema": "O IPCA é a cesta média de quem ganha de 1 a 40 salários mínimos (pesos da POF): o peso e a variação em 12 meses de cada grupo em novembro de 2026, comparados com a cesta de 12 meses da conta de exemplo (Educação pesa quase três vezes mais), e a Inflação pessoal, nova no timtimcash: 5,17% no exemplo, contra 4,82% do IPCA",
    "pilar": "Educação com produto · fonte oficial (IBGE)",
    "data_longa": "quarta-feira, 16 de dezembro de 2026",
    "data_curta": "quarta-feira, 16/12/2026",
    "data_mockup": "16 de dezembro",
    "hora": "10h00",
    "iso": "2026-12-16T10:00:00",
    "slides": [
        "Capa (fundo verde suave desde 14/12; era papel) · INFLAÇÃO · Sua inflação não é a do IPCA · Duas colunas empilhadas, “a cesta do IPCA” e “a sua cesta”, ligadas por faixas de cada grupo: Alimentação 21,7% e 26,4%; Habitação 15,4% e 30,2%; Transportes 20,0% e 13,4%; Saúde 13,7% e 3,8%; outros; Educação em coral, 6,2% e 17,5%.",
        "O QUE É O IPCA · A inflação oficial é uma cesta média. · Cupom “CESTA DO IPCA · peso de cada grupo · nov/26”: Alimentação 21,7%; Transportes 20,0%; Habitação 15,4%; Saúde 13,7%; Despesas pessoais 10,4%; Educação 6,2% (barra coral); Vestuário 4,6%; Comunicação 4,5%; Artigos de residência 3,5%; TOTAL 100%. · Nota: Famílias com renda de 1 a 40 salários mínimos; pesos da POF 2017-2018. Fonte: IBGE.",
        "EM 12 MESES · Cada grupo subiu de um jeito. · Régua com a linha “IPCA 4,82%”: acima dela, em coral, Alimentação 7,54%, Educação 5,95% (destaque), Despesas pessoais 5,65% e Saúde 5,14%; abaixo, em cinza, Comunicação 4,44%, Habitação 3,79%, Artigos de residência 3,29%, Vestuário 2,62% e Transportes 2,60%. · Nota: Variação acumulada em 12 meses até novembro de 2026. Fonte: IBGE.",
        "NO EXEMPLO · A sua cesta tem outros pesos. · Barras em par (cinza: IPCA, novembro de 2026; coral: exemplo, 12 meses): Habitação 15,4% e 30,2%; Alimentação 21,7% e 26,4%; Educação 6,2% e 17,5% (destaque); Transportes 20,0% e 13,4%; Saúde 13,7% e 3,8%. · Nota: Em % do gasto de consumo. No exemplo, de dezembro de 2025 a novembro de 2026: a escola pesa quase três vezes o que pesa no IPCA, e a casa, quase o dobro.",
        "NOVO NO TIMTIMCASH · Quanto os preços subiram para você. · A Inflação pessoal faz a conta do IPCA com os seus gastos, no período que você escolher. · Tela real no celular (relógio em 16/12/2026): o cartão Período, “dez/25 a nov/26 · 12 meses”, com 12 meses, No ano, 5 anos e Tudo; e os três números: Sua inflação 5,17%; Acima da inflação oficial +0,35 ponto; Inflação oficial (IPCA) 4,82%. · Nota: Tela real do timtimcash, com dados de exemplo.",
        "A CONTA · Quanto você gasta vezes quanto subiu. · No exemplo, a conta de Habitação. Somados os 9 grupos, dá 5,17%. · Tela real no celular, “Como a conta é feita”: 1 Quanto você gasta R$ 30,15 (de cada R$ 100); × 2 Quanto os preços subiram 3,80%; = 3 Quanto pesou para você R$ 1,15 (os R$ 30,15 passaram a custar R$ 31,30). · Nota: Tela real do timtimcash, com dados de exemplo. A alta de cada grupo é calculada mês a mês e pode diferir em centésimos da do IBGE.",
        "Fechamento (fundo verde) · Quanto subiu para você? · Inflação pessoal no timtimcash Premium, no computador ou no celular. · Botão: Link na bio.",
    ],
    "legenda": (
        "A inflação oficial é uma média. A sua tem outros pesos.\n\n"
        "O IPCA mede os preços para famílias com renda de 1 a 40 salários mínimos, com os pesos da POF 2017-2018. "
        "Em novembro de 2026, Alimentação e bebidas pesava 21,7% da cesta; Transportes, 20,0%; Habitação, 15,4%; Educação, 6,2%. "
        "Em 12 meses, o índice subiu 4,82%; Educação, 5,95%; e Alimentação e bebidas, 7,54%.\n\n"
        "No nosso exemplo, de dezembro de 2025 a novembro de 2026, a escola levou 17,5% dos gastos de consumo, quase três vezes o peso de Educação no IPCA; "
        "a casa, 30,2%, quase o dobro. Com esses pesos, os preços do que essa família compra subiram 5,17% em 12 meses, contra 4,82% do IPCA.\n\n"
        "Novo no timtimcash: a Inflação pessoal. Ela separa os seus gastos nos 9 grupos do IPCA, aplica a alta de cada grupo segundo o IBGE "
        "e mostra a conta passo a passo, no período que você escolher.\n\n"
        "A Inflação pessoal é do timtimcash Premium.\n\n"
        "Tela real do timtimcash, com dados de exemplo.\n\n"
        "Fonte: IBGE, IPCA de novembro de 2026 (divulgado em 11/12/2026).\n\n"
        "Acesse pelo navegador, no computador ou no celular: timtimcash.com\n\n"
        "#inflacao #ipca #inflacaopessoal #financaspessoais #timtimcash"
    ),
    "justificativa": [
        ("Por que agora", "Segunda quinzena de dezembro, quando a inflação do ano vira assunto e chegam os reajustes de 2027 (mensalidade, aluguel), e três dias depois de a Inflação pessoal entrar no site (13/12/2026). O IPCA é citado o tempo todo, mas pouca gente sabe que ele é uma média com pesos fixos."),
        ("O que desperta interesse", "A capa põe as duas cestas lado a lado e a faixa de Educação que engrossa de 6,2% para 17,5%: a pergunta “e a minha?” vem sozinha. O slide 5 responde no exemplo (5,17% contra 4,82%) e o 6 mostra a conta, em três passos."),
        ("Benefício para o público", "Entende o que o IPCA mede, vê que cada grupo sobe diferente e aprende como a própria cesta muda a inflação que sente: peso no gasto vezes a alta do grupo, somado."),
        ("Como contribui para o perfil", "Lança a Inflação pessoal com educação financeira de fonte oficial (IBGE, novembro de 2026) e duas telas reais novas, coerentes com os outros posts da conta de exemplo (aluguel, escola, mercado)."),
    ],
    "alt": [
        "Inflação. Sua inflação não é a do IPCA. Duas colunas empilhadas, a cesta do IPCA e a sua cesta, ligadas por faixas: Alimentação, 21,7% no IPCA e 26,4% na sua cesta; Habitação, 15,4% e 30,2%; Transportes, 20,0% e 13,4%; Saúde, 13,7% e 3,8%; outros; e Educação, em coral, de 6,2% para 17,5%.",
        "O que é o IPCA: a inflação oficial é uma cesta média. Um cupom com o peso de cada grupo em novembro de 2026: Alimentação, 21,7%; Transportes, 20,0%; Habitação, 15,4%; Saúde, 13,7%; Despesas pessoais, 10,4%; Educação, 6,2%; Vestuário, 4,6%; Comunicação, 4,5%; Artigos de residência, 3,5%; total, 100%. Famílias com renda de 1 a 40 salários mínimos; pesos da POF 2017-2018. Fonte: IBGE.",
        "Em 12 meses, cada grupo subiu de um jeito. Uma régua com a linha do IPCA em 4,82%. Acima dela: Alimentação, 7,54%; Educação, 5,95%, em destaque; Despesas pessoais, 5,65%; Saúde, 5,14%. Abaixo: Comunicação, 4,44%; Habitação, 3,79%; Artigos de residência, 3,29%; Vestuário, 2,62%; Transportes, 2,60%. Variação acumulada em 12 meses até novembro de 2026, segundo o IBGE.",
        "No exemplo, a sua cesta tem outros pesos. Barras em par, o IPCA de novembro de 2026 e o exemplo em 12 meses, em porcentagem do gasto de consumo: Habitação, 15,4% e 30,2%; Alimentação, 21,7% e 26,4%; Educação, 6,2% e 17,5%, em destaque; Transportes, 20,0% e 13,4%; Saúde, 13,7% e 3,8%. No exemplo, de dezembro de 2025 a novembro de 2026, a escola pesa quase três vezes o que pesa no IPCA, e a casa, quase o dobro.",
        "Novo no timtimcash: quanto os preços subiram para você. A Inflação pessoal faz a conta do IPCA com os seus gastos, no período que você escolher. Tela real no celular, com dados de exemplo: período de dezembro de 2025 a novembro de 2026, 12 meses, com as opções 12 meses, No ano, 5 anos e Tudo; Sua inflação, 5,17%; Acima da inflação oficial, mais 0,35 ponto; Inflação oficial (IPCA), 4,82%.",
        "A conta: quanto você gasta vezes quanto subiu. No exemplo, a conta de Habitação; somados os 9 grupos, dá 5,17%. Tela real no celular, com dados de exemplo, em três passos: 1, quanto você gasta, R$ 30,15 de cada R$ 100 gastos no período; vezes 2, quanto os preços subiram, 3,80%, segundo o IBGE; igual a 3, quanto pesou para você, R$ 1,15 a mais em cada R$ 100: os R$ 30,15 passaram a custar R$ 31,30. A alta de cada grupo é calculada mês a mês e pode diferir em centésimos da do IBGE.",
        "Quanto subiu para você? Inflação pessoal no timtimcash Premium, no computador ou no celular. Link na bio.",
    ],
    "fontes": [
        ("IBGE · IPCA fica em 0,36% em novembro (4,82% em 12 meses), release de 11/12/2026", "https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/49019-ipca-fica-em-0-36-em-novembro"),
        ("IBGE SIDRA · IPCA Brasil, novembro de 2026: peso mensal de cada grupo (consultado em 12/12/2026)", "https://sidra.ibge.gov.br/home/ipca/brasil"),
        ("IBGE · Indicadores IBGE, IPCA novembro de 2026: variações acumuladas em 12 meses por grupos", "https://biblioteca.ibge.gov.br/visualizacao/periodicos/236/inpc_ipca_2026_nov.pdf"),
        ("IBGE · Índice Nacional de Preços ao Consumidor Amplo (famílias de 1 a 40 salários mínimos; pesos da POF 2017-2018)", "https://www.ibge.gov.br/estatisticas/economicas/precos-e-custos/9256-indice-nacional-de-precos-ao-consumidor-amplo.html"),
        ("Banco Central do Brasil · SGS, séries 433 (IPCA) e 1635 a 1643 (grupos do IPCA), as variações mensais que a tela usa", "https://www3.bcb.gov.br/sgspub/"),
    ],
    "telas": [
        "telas/celular-inflacao-12m.png · Inflação pessoal no celular, build 2026-12-14.4, relógio em 16/12/2026 10:00, plano Premium, 12 meses (dez/25 a nov/26); página inteira (390 px, escala 3) com o botão + flutuante escondido; recortados o cartão Período e os três números (slide 5) e “Como a conta é feita” (slide 6)",
    ],
}


# ---- Revisão de 30/11/2026, para gerar mais engajamento: um convite no fim da legenda (pergunta ou envio), as Calculadoras
# onde a conta cabe e, nos Reels, gancho e trilha. As mudanças ficam num lugar só: dez_v2.py, na pasta do avulso de 30/11.
# Quem refizer este post (números novos) mexe no POST acima; o convite entra sozinho aqui embaixo.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..", "avulsos",
                                  "2026-11-30_crescimento-lote1"))
from dez_v2 import aplicar as _aplicar  # noqa: E402
POST = _aplicar(POST["pasta"], POST)
