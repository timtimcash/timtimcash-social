# -*- coding: utf-8 -*-
"""Revisão das legendas de janeiro e fevereiro de 2027 para gerar mais engajamento (01/12/2026), na mesma linha de dezembro (dez_v2.py):
- cada legenda fecha com um convite só, o que cabe no assunto: uma pergunta de verdade (comentário), "salve" ou "envie para";
- onde a conta cabe, a legenda leva às Calculadoras do site (16/01, 06/02, 13/02 e 24/02);
- os posts que já tinham convite (02, 04, 06, 10 e 27/01) ficam como estão.
Os Reels ganham gancho e trilha depois do resultado dos Trial Reels de dezembro; aqui ficam só os textos.
"""
CALC = "timtimcash.com/calculadoras"
MARCAS = ("Remessas ao exterior são do timtimcash Premium", "Relatórios são do timtimcash Premium", "A Simulação futura é do timtimcash Premium",
          "Comparar é do timtimcash Premium", "O Diagnóstico do slide 2 fica em Relatórios", "Tela real do timtimcash")


def _calc(pergunta, aba, extra=""):
    return f"{pergunta} Calculadoras do timtimcash, aba {aba}{extra}. Grátis e sem cadastro: {CALC}"


# pasta -> bloco que entra no fim do texto, antes das linhas de plano, tela e fontes
LEGENDAS = {
    # janeiro
    "2027-01-07_reel-lance-na-hora": "Você anota o gasto na hora ou no fim do dia?",
    "2027-01-08_habito-leva-66-dias": "Qual hábito com o dinheiro você quer começar em 2027?",
    "2027-01-11_remessas-quanto-foi-para-fora": "Você sabe quanto mandou para fora em 2026?",
    "2027-01-13_reel-ipva-desconto-a-vista": "Você paga o IPVA à vista ou parcelado?",
    "2027-01-14_passo-3-os-limites": "Qual categoria você vai limitar primeiro?",
    "2027-01-15_reel-insights-o-que-o-mes-diz": "Você compara o seu mês com a sua média?",
    "2027-01-16_o-que-se-repete-todo-mes": _calc("E guardados, quanto viram R$ 50 por mês?", "Aplicação mensal")
                                           + "\n\nQual gasto se repete todo mês na sua casa?",
    "2027-01-18_reel-passo-4-e-se-2027-apertar": "Qual susto você testaria primeiro: renda menor ou despesas mais caras?",
    "2027-01-20_traga-3-meses-de-historico": "Quantos meses de histórico você tem anotados?",
    "2027-01-21_reel-ha-quanto-tempo-esta-la-fora": "Há quanto tempo você tem dinheiro lá fora?",
    "2027-01-22_seus-dados-guardados": "O que mais pesa para você confiar num site de finanças?",
    "2027-01-23_reel-cascata-do-seu-2026": "Qual categoria foi o maior degrau do seu 2026?",
    "2027-01-28_reel-janeiro-contra-janeiro": "O seu janeiro veio maior ou menor que o do ano passado?",
    "2027-01-29_fechamento-de-2026-la-fora": "Envie para quem tem conta lá fora.",
    "2027-01-30_reel-revisao-de-sabado": "Salve para o próximo sábado.",
    # fevereiro
    "2027-02-01_fevereiro-do-seu-dinheiro": "Qual dessas datas mais pesa no seu fevereiro?",
    "2027-02-03_reel-o-ano-escolar-numa-conta": "Envie para quem está fazendo as contas da escola.",
    "2027-02-04_remessas-da-planilha-para-o-site": "As suas remessas estão numa planilha?",
    "2027-02-05_reel-o-envelope-do-carnaval": "Envie para quem vai pular o Carnaval com você.",
    "2027-02-06_gasto-anual-vira-mensal": _calc("Quanto guardar por mês para uma conta do ano que vem?", "Aplicação mensal",
                                                 ": informe quanto precisa e em quantos meses")
                                           + "\n\nQual conta anual mais pesa na sua casa?",
    "2027-02-10_reel-quanto-custou-o-carnaval": "Você fez o envelope? Sobrou ou faltou?",
    "2027-02-11_ir-saude-e-educacao-o-que-deduz": "Salve para a hora de declarar.",
    "2027-02-12_reel-tudo-de-la-fora-numa-tela": "Você acompanha o que tem lá fora num lugar só?",
    "2027-02-13_transferencia-nao-e-gasto": _calc("Quanto vira guardar R$ 1.500 por mês?", "Aplicação mensal")
                                             + "\n\nVocê lança a reserva como despesa ou como transferência?",
    "2027-02-15_reel-fluxo-o-ano-numa-tela": "Você sabe quanto guardou em 2026?",
    "2027-02-17_realizado-previsto-e-ambos": "Qual dos três você olha primeiro?",
    "2027-02-18_reel-atalhos-no-computador": "Qual atalho você mais usaria?",
    "2027-02-19_la-fora-na-declaracao": "Envie para quem tem investimento lá fora.",
    "2027-02-20_reel-faxina-de-sabado": "Quantos lançamentos sem categoria estão esperando a sua faxina?",
    "2027-02-22_informe-de-rendimentos-o-que-conferir": "Envie para quem ainda não guardou o informe.",
    "2027-02-23_reel-meta-de-receita": "Envie para quem tem renda extra.",
    "2027-02-24_dividas-qual-pagar-primeiro": _calc("Não sabe o juro de cada dívida?", "Financiamento",
                                                     ": informe o valor, a parcela e o prazo"),
    "2027-02-25_reel-nova-remessa-cambio-na-hora": "Você confere quanto custou cada dólar da remessa?",
    "2027-02-26_fevereiro-fechou-5-perguntas": "Qual das 5 é a mais difícil de responder?",
    "2027-02-27_reel-o-dia-10-de-marco": "Qual dia do mês junta mais contas na sua casa?",
}


def nova_legenda(pasta, leg):
    bloco = LEGENDAS[pasta]
    if bloco not in leg:
        i = min(i for i in (leg.find("\n\n" + m) for m in MARCAS) if i >= 0)
        leg = leg[:i] + "\n\n" + bloco + leg[i:]
    assert len(leg) < 2200 and "—" not in leg and "–" not in leg
    assert len([w for w in leg.split() if w.startswith("#")]) <= 5
    return leg


def alt_com_trilha(alt):
    """Desde 02/12/2026 os 20 Reels têm trilha original (reels_janfev_som.py): o texto alternativo diz isso."""
    import re
    if "com trilha" in alt:
        return alt
    novo, n = re.subn(r"^Reel de (\d+) segundos\.", r"Reel de \1 segundos, com trilha instrumental.", alt, count=1)
    assert n == 1, alt[:60]
    assert len(novo) <= 1000, len(novo)
    return novo


def aplicar(pasta, post):
    """Chamada no fim de cada arquivo de dados de janeiro e fevereiro: aplica as mudanças de 01 e 02/12/2026 sobre o POST."""
    if pasta in LEGENDAS:
        post["legenda"] = nova_legenda(pasta, post["legenda"])
    if "_reel-" in pasta:
        post["alt"] = [alt_com_trilha(post["alt"][0])]
    return post


if __name__ == "__main__":
    assert len(LEGENDAS) == 35, len(LEGENDAS)
    print("ok", len(LEGENDAS))
