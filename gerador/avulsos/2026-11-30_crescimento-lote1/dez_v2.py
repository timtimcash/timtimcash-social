# -*- coding: utf-8 -*-
"""Revisão dos 12 posts de dezembro que já estavam na fila (30/11/2026), para gerar mais engajamento:
- toda legenda fecha com um convite só: uma pergunta de verdade (comentário) ou, em 05 e 23/12, o envio para alguém;
  onde a conta cabe, a legenda leva às Calculadoras do site (10, 16 e 21/12);
- os Reels de 09, 11 e 17/12 viram Trial Reel (vão primeiro só para quem não segue a conta), com gancho novo na frente
  e trilha; o de 20/12 continua Reel da grade e ganha trilha;
- a capa do carrossel de 02/12 troca o título pela promessa (4 datas de dezembro que mexem no seu dinheiro).
Este arquivo guarda as mudanças de texto; os vídeos saem de reels_dez_v2.py.
"""
CALC = "timtimcash.com/calculadoras"
MARCAS = ("A Sazonalidade do slide 2", "Relatórios são do timtimcash Premium", "A Inflação pessoal é do timtimcash Premium", "Relatórios e a Simulação futura são",
          "Remessas ao exterior são do timtimcash Premium", "Tela real do timtimcash")

# data original na pasta do post -> (nova abertura ou None, bloco que entra no fim do texto, antes das linhas de plano, tela e fontes)
LEGENDAS = {
    "2026-12-02_dezembro-do-seu-dinheiro": (None, "Salve para consultar durante o mês. E qual dessas datas mais pesa no seu dezembro?"),
    "2026-12-04_por-que-a-segunda-parcela-vem-menor": (None, "Conhece alguém que vai estranhar o valor da 2ª parcela? Envie este post."),
    "2026-12-07_janeiro-caro-o-que-chega-junto": (None, "Qual conta de janeiro mais pesa na sua casa: IPVA, IPTU ou material escolar?"),
    "2026-12-09_reel-a-jornada-la-fora": ("US$ 12.000 enviados lá fora: quanto rendeu?", "E você, sabe quanto da sua carteira lá fora é rendimento?"),
    "2026-12-10_o-preco-do-dinheiro-emprestado": (None, "Quer saber o juro de um empréstimo ou de um parcelado? Calculadoras do timtimcash, aba Financiamento. "
                                                  f"Grátis e sem cadastro: {CALC}\n\nQual dessas taxas mais surpreendeu você?"),
    "2026-12-11_reel-quatro-perguntas-antes-de-gastar": (None, "Qual das 4 é a mais difícil de responder?"),
    # 14/12/2026: com a Inflação pessoal no site, o convite deixa as Calculadoras e pergunta pela inflação de quem lê
    "2026-12-16_sua-inflacao-nao-e-a-do-ipca": (None, "E a sua inflação: você acha que ficou acima ou abaixo do IPCA?"),
    "2026-12-17_reel-dolar-e-euro": ("Rendeu em euro e perdeu em reais: como pode?", "Você acompanha o que tem lá fora em dólar, em reais ou nos dois?"),
    "2026-12-20_reel-seu-ano-num-arquivo": (None, "Onde fica o histórico das suas finanças hoje: numa planilha, num caderno ou só no extrato do banco?"),
    "2026-12-21_metas-de-2027-que-da-para-medir": (None, "Quanto guardar por mês para chegar lá? Calculadoras do timtimcash, aba Aplicação mensal. "
                                                   f"Grátis e sem cadastro: {CALC}\n\nQual é a sua meta número 1 para 2027?"),
    "2026-12-23_viagem-para-fora-o-iof": (None, "Vai viajar para fora em 2027? Envie para quem vai com você."),
    "2026-12-28_anote-quanto-ha-la-fora": (None, "Você anota o saldo de 31/12 todo ano?"),
}

# Reels: (trecho antigo do texto alternativo, trecho novo) e a linha nova do roteiro
ALTS = {
    "2026-12-09_reel-a-jornada-la-fora": [("Reel de 18 segundos. Num fundo escuro,",
        "Reel de 20 segundos, com trilha instrumental. Abre com a frase: US$ 12.000 enviados. Quanto rendeu? Depois, num fundo escuro,")],
    "2026-12-11_reel-quatro-perguntas-antes-de-gastar": [("Reel de 21 segundos. Num fundo escuro,",
        "Reel de 23 segundos, com trilha. Abre com a frase: antes de gastar o 13º, 4 perguntas. Num fundo escuro,"),
        (" Se tiver, ela vem primeiro.", "")],
    "2026-12-17_reel-dolar-e-euro": [("Reel de 21 segundos. Quanto você tem lá fora?",
        "Reel de 23 segundos, com trilha instrumental. Abre com a frase: rendeu em euro, perdeu em reais. Depois: quanto você tem lá fora?")],
    "2026-12-20_reel-seu-ano-num-arquivo": [("Reel de 22 segundos.", "Reel de 22 segundos, com trilha instrumental.")],
}
GANCHOS = {
    "2026-12-09_reel-a-jornada-la-fora": "0 a 1,5 s · Gancho novo (tinta), inteiro desde o primeiro quadro · INVESTIMENTO NO EXTERIOR · US$ 12.000 enviados. Quanto rendeu? · As cenas seguintes começam 1,5 s depois. Trilha original.",
    "2026-12-11_reel-quatro-perguntas-antes-de-gastar": "0 a 1,5 s · Gancho novo (tinta), inteiro desde o primeiro quadro · 13º SALÁRIO · Antes de gastar o 13º, 4 perguntas. · As cenas seguintes começam 1,5 s depois. Trilha original.",
    "2026-12-17_reel-dolar-e-euro": "0 a 1,5 s · Gancho novo (tinta), inteiro desde o primeiro quadro · INVESTIMENTO NO EXTERIOR · Rendeu em euro. Perdeu em reais. · As cenas seguintes começam 1,5 s depois. Trilha original.",
}
TRIAL = set(GANCHOS)          # viram Trial Reel, com compartilhamento automático se forem bem em 72 h


def nova_legenda(pasta, leg):
    abertura, bloco = LEGENDAS[pasta]
    if abertura and not leg.startswith(abertura):
        leg = abertura + "\n\n" + leg
    if bloco not in leg:
        i = min(i for i in (leg.find("\n\n" + m) for m in MARCAS) if i >= 0)
        leg = leg[:i] + "\n\n" + bloco + leg[i:]
    assert len(leg) < 2200 and "—" not in leg and "–" not in leg
    return leg


def novo_alt(pasta, alt):
    for velho, novo in ALTS.get(pasta, []):
        if velho in alt:
            alt = alt.replace(velho, novo, 1)
    assert len(alt) <= 1000, (pasta, len(alt))
    return alt


def aplicar(pasta, post):
    """Chamada no fim de cada arquivo de dados de dezembro: aplica as mudanças de 30/11/2026 sobre o POST."""
    post["legenda"] = nova_legenda(pasta, post["legenda"])
    if pasta in ALTS:
        post["alt"] = [novo_alt(pasta, post["alt"][0])]
        assert ALTS[pasta][0][1] in post["alt"][0], "o texto alternativo de " + pasta + " mudou: confira ALTS"
    if pasta in GANCHOS and GANCHOS[pasta] not in post["slides"]:
        post["slides"].insert(1, GANCHOS[pasta])
    if pasta in TRIAL:
        post["plataforma"] = "Instagram · Trial Reel (vai primeiro só para quem não segue a conta)"
    return post
