# -*- coding: utf-8 -*-
"""Quarta 03/02/2027 · Reel "O ano escolar numa conta" (volta às aulas e produto: modo Previsto da Visão geral; capa tinta). Equipe fr.
Telas refeitas em 16/12/2026 no build 2026-12-14.4 (as de outubro eram do build 2026-10-19.5): mesma conta, mesmo relógio e mesma janela; o que mudou está no LEIAME da semana.
Vídeo, capa e prévia gerados por equipes/fr/reel_03.py (assert nos números lidos da tela); telas capturadas por
equipes/fr/captura_03.py no site build 2026-10-19.5, na conta de base (J/base_app, sem mudança), no celular (390 px em escala 3),
relógio da página em 03/02/2027 10:00, tudo pela interface: Visão geral (Realizado, Fevereiro 2027) › toque em "Previsto" › toque no
mês › "Ano atual" (o calendário mostra "1 jan 2027 a 31 dez 2027") › "Aplicar" › a página rola até "Maiores despesas": "Educação
R$ 18.626,00 · 32%" › toque em "Educação" › Transações com a categoria e o Ano 2027: "14 transações · 3 pagas · 11 pendentes · somam
R$ 18.626,00 · 804 no histórico".
De onde vem cada número: escola R$ 1.450 todo dia 10, lançada como "Fixa" desde outubro de 2026 (em 2027, a de janeiro paga e as de
fevereiro a dezembro pendentes), material escolar R$ 940 (pago em 12/01) e uniforme R$ 286 (pago em 18/01).
12 × 1.450 + 940 + 286 = 18.626; 18.626 ÷ 12 = 1.552,17; (940 + 286) ÷ 12 = 102,17 por mês acima da mensalidade.
Diferença do que já saiu: 07/12 listou o que chega junto em janeiro e 14/12 lançou as fixas de 2027; aqui é a conta do ano escolar
inteiro, com o modo Previsto e o ano de 2027 (o que já está contratado entra na soma), e o custo por mês. O carrossel de 17/02 (fb)
explica os três modos; este Reel usa só o Previsto, para uma categoria no ano."""

POST = {
    "pasta": "2027-02-03_reel-o-ano-escolar-numa-conta",
    "tipo": "reel",
    "plataforma": "Instagram",
    "formato": "Reel de 20 segundos (1080 × 1920, 9:16), com capa própria na grade",
    "formato_curto": "Reel de 20 s",
    "tema": "O ano escolar numa conta: com o modo Previsto e o ano de 2027 na Visão geral, Educação soma R$ 18.626 (escola, material e uniforme), porque as mensalidades lançadas como Fixa já estão lá; por mês, R$ 1.552",
    "pilar": "Volta às aulas · produto (Visão geral, modo Previsto)",
    "data_longa": "quarta-feira, 3 de fevereiro de 2027",
    "data_curta": "quarta-feira, 03/02/2027",
    "data_mockup": "3 de fevereiro",
    "hora": "10h00",
    "iso": "2027-02-03T10:00:00",
    "video": "saida/2027-02-03_reel-o-ano-escolar-numa-conta/reel.mp4",
    "capa": "saida/2027-02-03_reel-o-ano-escolar-numa-conta/capa.jpg",
    "previa": "saida/2027-02-03_reel-o-ano-escolar-numa-conta/previa.mp4",
    "slides": [
        "Capa da grade (tinta) · VOLTA ÀS AULAS · O ano escolar numa conta. (“numa conta.” em menta) · 12 colunas de jan a dez (escola em coral; janeiro mais alto, com material e uniforme em âmbar) e “R$ 18.626” grande em menta.",
        "0 a 2,8 s · Gancho (tinta) · VOLTA ÀS AULAS · Quanto custa o ano escolar? · Desde o primeiro quadro, as 12 colunas sobem e o contador soma cada uma até R$ 18.626 (em 0,8 s); legenda: Escola, 12 × R$ 1.450; Material e uniforme, R$ 1.226.",
        "2,9 a 6,6 s · Na Visão geral, toque em Previsto e escolha 2027. · Tela real da Visão geral no celular (03/02/2027): toque em “Previsto”, toque no mês, “Ano atual” e “Aplicar”; anéis em “Ano 2027” e “Previsto”. · Nota: Tela real do timtimcash, com dados de exemplo.",
        "6,8 a 9,2 s · Educação em 2027: R$ 18.626. · A página desce até “Maiores despesas”; anel em “Educação R$ 18.626,00 · 32%”.",
        "9,3 a 11,5 s · São 14 lançamentos: 3 pagos e 11 pendentes. · Toque em Educação: Transações com a categoria e o Ano 2027; anel em “14 transações · 3 pagas · 11 pendentes · somam R$ 18.626,00”.",
        "11,6 a 13,5 s · Previsto inclui o que já está contratado. · A lista desce pelas mensalidades “Escola · Fixa · pendente” de dezembro, novembro e outubro; anel na de dezembro.",
        "13,8 a 17,4 s · Por mês, R$ 1.552. · “R$ 18.626 ÷ 12 meses”: as 12 colunas se espalham por igual e a pílula “R$ 1.552 por mês” aparece; legenda: Mensalidade, R$ 1.450; Material e uniforme, + R$ 102 por mês.",
        "17,4 a 20,3 s · Fechamento (verde) · Visão geral no timtimcash · Acesse pelo navegador, no computador ou no celular. · Link na bio.",
    ],
    "legenda": (
        "Quanto custa o ano escolar? Dá para saber agora, em fevereiro.\n\n"
        "No exemplo do vídeo, a mensalidade da escola é de R$ 1.450, lançada como Fixa, todo dia 10. Em janeiro vieram o material "
        "(R$ 940) e o uniforme (R$ 286). No ano, Educação soma R$ 18.626: R$ 1.552 por mês, R$ 102 a mais que a mensalidade.\n\n"
        "Para ver a conta do ano inteiro, use o modo Previsto na Visão geral e escolha o ano de 2027. O Previsto inclui o que ainda "
        "está pendente: as mensalidades de fevereiro a dezembro já estão lá, porque foram lançadas como Fixa. Um toque em Educação "
        "abre os 14 lançamentos: 3 pagos e 11 pendentes.\n\n"
        "Tela real do timtimcash, com dados de exemplo.\n\n"
        "Crie sua conta com nome, e-mail e senha e comece no plano Grátis.\n\n"
        "Acesse pelo navegador, no computador ou no celular: timtimcash.com\n\n"
        "#voltaasaulas #educacaofinanceira #controlefinanceiro #financaspessoais #timtimcash"
    ),
    "justificativa": [
        ("Por que agora", "Começo de fevereiro, com as aulas voltando e o material e o uniforme recém-pagos: é quando a família quer saber quanto a escola vai custar no ano."),
        ("O que desperta interesse", "Uma pergunta que toda família com filho na escola faz e a resposta em número já no primeiro segundo (R$ 18.626), com as 12 colunas do ano se somando."),
        ("Benefício para o público", "Aprende a ver o custo anual de uma categoria com o modo Previsto, e a pensar no custo por mês (R$ 1.552, não só a mensalidade de R$ 1.450) para planejar."),
        ("Como contribui para o perfil", "Mostra um uso novo da Visão geral (Previsto e Ano) e do toque na categoria que leva às transações, com tela real e toques visíveis."),
    ],
    "alt": [
        "Reel de 20 segundos. Num fundo escuro, a pergunta Quanto custa o ano escolar?, com 12 colunas de janeiro a dezembro que sobem e um contador que "
        "soma até R$ 18.626: escola, 12 vezes R$ 1.450, e material e uniforme, R$ 1.226, em janeiro. Depois, telas reais do timtimcash no celular, com "
        "dados de exemplo: na Visão geral, toques em Previsto, no mês, em Ano atual e em Aplicar; a página desce até Maiores despesas, com Educação em "
        "R$ 18.626,00. Um toque em Educação abre Transações: 14 transações, 3 pagas, 11 pendentes, somam R$ 18.626,00, e a lista mostra as mensalidades "
        "da escola como Fixa e pendente. Por fim, as 12 colunas se espalham por igual: R$ 18.626 dividido por 12 meses dá R$ 1.552 por mês, a mensalidade "
        "de R$ 1.450 mais R$ 102 de material e uniforme. Visão geral no timtimcash. Link na bio."
    ],
    "fontes": [],
    "telas": [
        "telas/celular-visao-geral-realizado-fevereiro.png · Visão geral no celular, Realizado, Fevereiro 2027 (site build 2026-12-14.4, conta de base, relógio em 03/02/2027 10:00) · 2,9 a 3,6 s (refeita em 16/12/2026 no build 2026-12-14.4)",
        "telas/celular-visao-geral-previsto-fevereiro.png · a mesma tela depois do toque em Previsto · 3,6 a 4,5 s (refeita em 16/12/2026 no build 2026-12-14.4)",
        "telas/celular-periodo-calendario.png e celular-periodo-ano-atual.png · o calendário do período (1 fev 2027 a 28 fev 2027) e, depois do toque em Ano atual, 1 jan 2027 a 31 dez 2027, com Aplicar · 4,5 a 5,7 s (refeita em 16/12/2026 no build 2026-12-14.4)",
        "telas/celular-visao-geral-previsto-ano-2027.png e celular-visao-geral-previsto-ano-2027-alta.png · Visão geral no Previsto e Ano 2027, de cima até Maiores despesas (janela alta): Educação R$ 18.626,00 · 32% · 5,7 a 9,4 s (refeita em 16/12/2026 no build 2026-12-14.4)",
        "telas/celular-transacoes-educacao-ano-2027-alta.png · Transações depois do toque em Educação: Ano 2027, 1 categoria, 14 transações · 3 pagas · 11 pendentes · somam R$ 18.626,00 · 804 no histórico, e a lista das 14 (janela alta) · 9,5 a 13,5 s (refeita em 16/12/2026 no build 2026-12-14.4)",
        "telas/caixas.json · posições medidas na captura e o texto de cada tela, usados nos anéis, nos toques e nos assert do roteiro",
    ],
}


# ---- Revisão de 01/12/2026, para gerar mais engajamento: um convite no fim da legenda (pergunta, "salve" ou "envie para") e as
# Calculadoras onde a conta cabe. As mudanças ficam num lugar só: janfev_v2.py, na pasta do avulso de 30/11/2026.
# Quem refizer este post (números novos) mexe no POST acima; o convite entra sozinho aqui embaixo.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..", "avulsos",
                                  "2026-11-30_crescimento-lote1"))
from janfev_v2 import aplicar as _aplicar  # noqa: E402
POST = _aplicar(POST["pasta"], POST)
