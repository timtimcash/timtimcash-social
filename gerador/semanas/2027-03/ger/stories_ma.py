# -*- coding: utf-8 -*-
"""Stories animados de março e abril de 2027, no formato "Responda de cabeça" (gerador de 11/12/2026, sem mudança: avulsos/2026-12-11_stories/stories.py).
Aqui só entram os roteiros. Os fatos de cada um estão em ../FATOS.md.

python3 stories_ma.py              # todos
python3 stories_ma.py 2027-03-16   # um
REEL_PREVIA="0.5 3 5.2 7.6 9.4 12.5" python3 stories_ma.py 2027-03-16
"""
import os, sys, re, json
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/timtimcash-social/gerador"
sys.path.insert(0, os.path.join(REPO, "avulsos", "2026-12-11_stories"))
import stories as G                                  # noqa: E402
NB = " "
BASE = os.environ.get("MARABR_SAIDA") or os.path.join(os.path.dirname(AQUI), "saida")
G.SAIDA = BASE; G.TRAB = os.path.join(os.path.dirname(AQUI), "trabalho")

ST = [
    dict(pasta="2027-03-02_story-100-reais-de-2017", eb="Inflação",
         gancho="R$" + NB + "100 de 2017. Quanto precisa <b>hoje</b> para comprar o mesmo?", curta="Para comprar o que R$" + NB + "100 compravam em 2017:",
         op=["Cerca de R$" + NB + "130", "*Mais de R$" + NB + "160"],
         rot="Pelo IPCA, de jan/2017 a nov/2026", num=(161.95, 2, "R$" + NB, ""),
         l1="Os preços subiram 61,95% no período.", l2="É a inflação oficial, medida pelo IBGE.",
         licao="Dinheiro parado <b>perde poder de compra</b> todo mês. Compare sempre com a inflação.",
         nota="IBGE, IPCA. Conta pela regra do Banco Central.",
         fim=("Faça a conta com o seu valor.", "Calculadoras do timtimcash, aba Corrigir valor. Grátis e sem cadastro.", "timtimcash.com/calculadoras"),
         tom=1, bpm=110, quando="2027-03-02T10:00:00"),
    dict(pasta="2027-03-16_story-desistir-7-ou-30-dias", eb="Compra pela internet",
         gancho="Comprou online e desistiu. <b>7 ou 30 dias</b> para devolver?", curta="O prazo para desistir da compra online:",
         op=["*7 dias", "30 dias"],
         rot="Direito de arrependimento", num="7 dias, do recebimento.",
         l1="Vale para compra fora da loja física: site, aplicativo ou telefone.", l2="O valor pago volta, corrigido.",
         licao="Os <b>30 dias</b> são outro prazo: o da loja para consertar um produto com defeito.",
         nota="Código de Defesa do Consumidor, arts. 18 e 49.",
         fim=("No perfil: 5 direitos de quem compra online.", "Salve o post de 13/03 para a próxima compra.", "Ver no perfil"),
         tom=-1, bpm=112, quando="2027-03-16T10:00:00"),
    dict(pasta="2027-03-23_story-rendeu-10-em-dolar", eb="Investir lá fora",
         gancho="Rendeu <b>10% em dólar</b>. E em reais, quanto foi?", curta="10% em dólar viram, em reais:",
         op=["Sempre 10%", "*Depende do câmbio"],
         rot="Se o dólar caiu 8% no período", num=(1.2, 1, "+", "%"),
         l1="US$" + NB + "1.000 viraram US$" + NB + "1.100.", l2="Mas o dólar foi de R$" + NB + "5,50 para R$" + NB + "5,06.",
         licao="Lá fora, o resultado em reais é o <b>rendimento vezes o câmbio</b>. Olhe os dois.",
         nota="Exemplo com números redondos, sem IOF e tarifas.",
         fim=("Veja o seu, em dólar e em reais.", "Remessas ao exterior, no timtimcash Premium.", "Link na bio"),
         tom=3, bpm=106, quando="2027-03-23T10:00:00"),
    dict(pasta="2027-03-30_story-remedio-aumento-ou-teto", eb="Remédios",
         gancho="O reajuste anual dos remédios é <b>aumento ou teto</b>?", curta="O reajuste de 31 de março é:",
         op=["Aumento automático", "*Teto de preço"],
         rot="O teto de 2026", num=(3.81, 2, "até ", "%"),
         l1="O governo define o máximo que cada remédio pode subir.", l2="A farmácia pode cobrar menos e dar desconto.",
         licao="Vale <b>pesquisar</b>: o mesmo remédio pode ter preços diferentes de uma farmácia para outra.",
         nota="CMED, resolução de março de 2026.",
         fim=("Quanto você gasta com farmácia?", "Busque em Transações, no timtimcash. No plano Grátis.", "Link na bio"),
         tom=0, bpm=108, quando="2027-03-30T10:00:00"),
    dict(pasta="2027-04-06_story-pre-preenchida", eb="Imposto de Renda 2027",
         gancho="A declaração <b>pré-preenchida</b> pode ser enviada sem conferir?", curta="A pré-preenchida já vem com os dados. E agora?",
         op=["Pode enviar direto", "*Precisa conferir"],
         rot="Os dados vêm de terceiros", num="Confira antes.",
         l1="Empresas, bancos, planos de saúde e médicos informam os valores.", l2="Se alguém informou errado, o erro vem junto.",
         licao="A Receita recomenda usar a pré-preenchida e <b>conferir cada dado</b> antes de enviar.",
         nota="Receita Federal, regras da declaração de 2026.",
         fim=("Amanhã no perfil: 5 conferências antes de enviar.", "E o ano de 2026 num arquivo, em Exportar, no timtimcash.", "Quarta, 07/04"),
         tom=2, bpm=110, quando="2027-04-06T10:00:00"),
    dict(pasta="2027-04-13_story-custo-ou-valor-de-hoje", eb="IR 2027 · Bens e direitos",
         gancho="Ações de R$" + NB + "10 mil que hoje valem R$" + NB + "15 mil: <b>qual valor</b> declarar?", curta="Compradas por R$" + NB + "10 mil, valem R$" + NB + "15 mil:",
         op=["*R$" + NB + "10 mil, o custo", "R$" + NB + "15 mil, o valor de hoje"],
         rot="Em Bens e Direitos", num=(10000, 0, "R$" + NB, ""),
         l1="Bens entram pelo valor de aquisição.", l2="O preço de mercado não atualiza a declaração.",
         licao="O ganho só aparece <b>na venda</b>. Guarde as notas de compra.",
         nota="Receita Federal, perguntas frequentes do IRPF. Lei 9.249/1995, art. 17.",
         fim=("Amanhã no perfil: 5 erros em Bens e Direitos.", "E o seu patrimônio numa tela, em Visão geral, no timtimcash.", "Quarta, 14/04"),
         tom=-2, bpm=112, quando="2027-04-13T10:00:00"),
    dict(pasta="2027-04-20_story-quanto-e-so-cambio", eb="Investir lá fora",
         gancho="US$" + NB + "1.000 comprados a R$" + NB + "5,00. O dólar foi a R$" + NB + "5,50. <b>Quanto é só câmbio</b>?", curta="De R$" + NB + "5,00 para R$" + NB + "5,50, em US$" + NB + "1.000:",
         op=["R$" + NB + "50", "*R$" + NB + "500"],
         rot="Ganho só de câmbio", num=(500, 0, "R$" + NB, ""),
         l1="US$" + NB + "1.000 vezes R$" + NB + "0,50 de diferença.", l2="O investimento nem precisou render.",
         licao="O câmbio <b>também devolve</b>: se o dólar voltar a R$" + NB + "5,00, esse ganho some.",
         nota="Exemplo com números redondos, sem IOF e tarifas.",
         fim=("Separe o câmbio do rendimento.", "Remessas ao exterior, no timtimcash Premium.", "Link na bio"),
         tom=1, bpm=106, quando="2027-04-20T10:00:00"),
    dict(pasta="2027-04-27_story-15-ou-tabela-do-salario", eb="IR 2027 · exterior",
         gancho="Rendimento de aplicação lá fora paga <b>15%</b> ou a tabela do salário?", curta="Rendimento de aplicação no exterior paga:",
         op=["A tabela do salário, até 27,5%", "*15% na declaração anual"],
         rot="Alíquota única", num=(15, 0, "", "%"),
         l1="Vale para juros, dividendos e ganhos de aplicações no exterior.", l2="Entram numa ficha à parte, sem deduções.",
         licao="A conta é feita <b>uma vez por ano</b>, na própria declaração.",
         nota="Lei 14.754/2023, art. 2º.",
         fim=("Amanhã no perfil: 3 coisas para fazer hoje.", "E tudo o que está lá fora numa tela, no timtimcash Premium.", "Quarta, 28/04"),
         tom=0, bpm=110, quando="2027-04-27T10:00:00"),
]


def alt(s):
    """Texto alternativo, pelo mesmo roteiro (como em avulsos/2026-12-11_stories/dados.py)."""
    limpo = lambda h: re.sub(r"<[^>]+>", "", h).replace(NB, " ")
    brl = lambda v, c: f"{v:,.{c}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    a, b = (limpo(o.lstrip("*")) for o in s["op"]); certa = "A" if s["op"][0].startswith("*") else "B"
    num = (f"{limpo(s['num'][2])}{brl(s['num'][0], s['num'][1])}{s['num'][3]}" if isinstance(s["num"], tuple) else s["num"])
    nome, linha, pil = s["fim"]
    t = (f"Story de {int(G.DUR)} segundos, com trilha instrumental. Em fundo {G.FUNDO_TXT[G.fundo_de(s)]}, {limpo(s['eb']).lower()}: {limpo(s['gancho'])} "
         f"Depois, duas respostas: A, {a}; B, {b}. Uma barra enche: pense antes de ver a resposta. A resposta {certa} fica verde. "
         f"{limpo(s['rot'])}: {num}. {limpo(s['l1'])} {limpo(s['l2'])} Em verde-claro: {limpo(s['licao'])} {limpo(s['nota'])} "
         f"No fechamento verde, o logotipo do timtimcash: {nome} {linha} {pil}.")
    t = re.sub(r"\s+", " ", t).replace("..", ".").replace("?.", "?").strip()
    assert len(t) <= 1000 and "—" not in t and "–" not in t, (s["pasta"], len(t))
    return t


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--alt"]
    if "--alt" in sys.argv:
        for s in ST: print(s["pasta"], len(alt(s)))
        sys.exit()
    for i, s in enumerate(ST):
        if not args or s["pasta"][:10] in args:
            G.fazer(s, 20 + i)
