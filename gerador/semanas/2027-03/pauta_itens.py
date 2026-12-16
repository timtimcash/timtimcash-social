# -*- coding: utf-8 -*-
"""Pauta de março e abril de 2027 (montada em 15/12/2026). Uma lista só, usada pela página de aprovação e pelo PAUTA.md do repositório.
Campos: id, dia, mes, tipo (car, reel, story), tam, tema, dest (Funcionalidade ou Premium, quando o site é o assunto do post), titulo, texto,
mec (salvar, mandar, comentar, busca, responder), site, fonte, estado.
Aprovada pelo dono em 16/12/2026, com o pedido de pelo menos 1 ou 2 posts de funcionalidade por semana e, de vez em quando, um do Premium.
Por isso, em 16/12: 05/03, 19/03, 31/03, 20/04 e 22/04 mudaram (os ids terminam em b). A versão aprovada antes está no histórico do repositório."""
ITENS = [
 # ---------------- MARÇO ----------------
 dict(id="m01", dia=1, mes=3, tipo="car", tam="7 slides", tema="IR", titulo="IR 2027: 7 papéis para juntar agora",
      texto="A lista do que separar antes de o programa abrir: informes de rendimentos, recibos de saúde e de educação, bens e saldos de 31/12, dívidas, contas lá fora, dados dos dependentes e o recibo da última declaração.",
      mec=["salvar", "busca"], site="Exportar: o ano de 2026 num arquivo", fonte="Receita Federal", estado="Texto sem números que dependem das regras de 2027"),
 dict(id="m02", dia=2, mes=3, tipo="story", tam="13 s", tema="Calculadoras", titulo="Responda de cabeça: R$ 100 de 2017 valem quanto hoje?",
      texto="Duas respostas, a certa fica verde, e o convite para o Reel do dia seguinte.",
      mec=["responder"], site="Calculadoras", fonte="IBGE (IPCA)", estado="Número fechado com o IPCA mais recente"),
 dict(id="m03", dia=3, mes=3, tipo="reel", tam="12 s", tema="Calculadoras", titulo="R$ 100 de 2017: quanto valem hoje?",
      texto="A conta em 12 segundos, com a resposta no fim. Fecha nas Calculadoras do site, abertas e sem cadastro.",
      mec=["comentar", "mandar"], site="Calculadoras, Corrigir valor", fonte="IBGE (IPCA), pelos índices do Banco Central", estado="Número fechado com o IPCA mais recente"),
 dict(id="m05b", dia=5, mes=3, tipo="car", tam="6 slides", tema="Categorias", dest="Funcionalidade", titulo="Mercado, restaurante ou delivery: para onde vai a sua alimentação?",
      texto="As categorias do site agora têm subcategorias: o grupo mostra o total e um toque abre cada parte. Tela a tela, com a conta de exemplo.",
      mec=["salvar", "comentar"], site="Visão geral e Orçamentos, por grupo e por subcategoria (Grátis)", fonte="Sem dado externo", estado="Novo em 16/12. Entra no lugar de 8 siglas, que fica na reserva"),
 dict(id="m07", dia=7, mes=3, tipo="reel", tam="15 s", tema="Exterior", dest="Funcionalidade", titulo="2026 lá fora: rendeu em dólar. E em reais?",
      texto="O ano fechado da conta de exemplo, nas duas moedas, na tela Rendimento ano a ano. Em outubro, o Reel sobre rendimento em dólar e em reais teve o maior alcance do mês (29).",
      mec=["mandar"], site="Remessas, Rendimento ano a ano (Premium)", fonte="Banco Central (PTAX do fim de 2026)", estado="Números em janeiro, com a PTAX de 31/12"),
 dict(id="m09", dia=9, mes=3, tipo="story", tam="13 s", tema="Exterior", titulo="Responda de cabeça: IOF da remessa, 1,1% ou 3,5%?",
      texto="Já está pronto: era o Story de 19/01, que sai de janeiro para caber no limite do mês.",
      mec=["responder"], site="Remessas", fonte="Decreto 6.306/2007", estado="Pronto. Decreto conferido de novo antes de publicar"),
 dict(id="m10", dia=10, mes=3, tipo="car", tam="6 slides", tema="Cartão", dest="Funcionalidade", titulo="Fatura do cartão: 4 linhas para ler antes de pagar",
      texto="Total e mínimo, parcelas que ainda vêm, juros do rotativo e compras em outra moeda. Os dois últimos slides mostram a fatura em PDF entrando no site, já com as categorias.",
      mec=["salvar", "mandar"], site="Importar, aba Fatura", fonte="Banco Central (juros do rotativo)", estado="Taxas do Banco Central na produção"),
 dict(id="m12", dia=12, mes=3, tipo="reel", tam="15 s", tema="Novidade", dest="Funcionalidade", titulo="IPCA de fevereiro saiu. E a sua inflação?",
      texto="O número do IBGE contra a inflação da conta de exemplo. Vira série: um Reel por mês, logo depois do IBGE.",
      mec=["comentar"], site="Inflação pessoal (Premium)", fonte="IBGE", estado="Número no dia da divulgação. Data a confirmar no calendário do IBGE"),
 dict(id="m13", dia=13, mes=3, tipo="car", tam="7 slides", tema="Consumidor", titulo="Comprou pela internet? 5 direitos que valem para você",
      texto="Sete dias para desistir, garantia de 30 ou 90 dias, oferta que obriga a loja, preço diferente no Pix e informação clara do total. Sai na véspera da Semana do Consumidor.",
      mec=["mandar", "salvar", "busca"], site="Transações: a compra achada pela busca", fonte="Código de Defesa do Consumidor; Lei 13.455/2017", estado="Artigos conferidos no Planalto na produção"),
 dict(id="m15", dia=15, mes=3, tipo="reel", tam="12 s", tema="Consumidor", titulo="Deu defeito no dia 80. Ainda tem garantia?",
      texto="Dia do Consumidor. A resposta aparece no fim: 90 dias por lei para bens duráveis, além da garantia do fabricante.",
      mec=["comentar", "mandar"], site="Transações: data e valor da compra", fonte="Código de Defesa do Consumidor, arts. 26 e 50", estado="Artigos conferidos no Planalto na produção"),
 dict(id="m16", dia=16, mes=3, tipo="story", tam="13 s", tema="Consumidor", titulo="Responda de cabeça: comprou online e desistiu. 7 ou 30 dias?",
      texto="Reforça o carrossel de sábado e leva ao post de quarta.",
      mec=["responder"], site="Nenhuma", fonte="Código de Defesa do Consumidor, art. 49", estado="Novo"),
 dict(id="m17", dia=17, mes=3, tipo="car", tam="7 slides", tema="IR", titulo="Malha fina: 4 números que precisam bater",
      texto="Rendimentos e informes, despesas médicas e recibos, dependentes e bens. O que a Receita cruza e como conferir antes de enviar.",
      mec=["salvar", "busca"], site="Exportar e Transações por categoria", fonte="Receita Federal", estado="Dados de malha da Receita conferidos na produção"),
 dict(id="m19b", dia=19, mes=3, tipo="reel", tam="12 s", tema="Pendentes", dest="Funcionalidade", titulo="O que vence esta semana? Pendentes em 12 segundos",
      texto="Contas a pagar e a receber numa tela só, agrupadas por data ou por conta. O aviso por e-mail no dia do vencimento é do Premium.",
      mec=["salvar", "mandar"], site="Pendentes (Grátis) e o aviso por e-mail (Premium)", fonte="Sem dado externo", estado="Novo em 16/12. Entra no lugar de R$ 300 por mês, que fica na reserva"),
 dict(id="m21", dia=21, mes=3, tipo="car", tam="6 slides", tema="Exterior", titulo="Qual dólar vai na declaração?",
      texto="Bens e saldos, rendimentos e custo de cada remessa: cada um tem a sua cotação. Para quem investe lá fora e declara em 2027.",
      mec=["salvar", "mandar"], site="Remessas: câmbio de cada remessa e fechamentos", fonte="Receita Federal; Lei 14.754/2023", estado="Conferir com as Perguntas e Respostas de 2027"),
 dict(id="m22", dia=22, mes=3, tipo="reel", tam="12 s", tema="Páscoa", titulo="Ovo de Páscoa: quanto custa o quilo?",
      texto="A conta do ovo contra a barra, com preços de exemplo. Sem dizer o que comprar: só a conta.",
      mec=["mandar", "comentar"], site="Nenhuma: fecha com o site", fonte="Preços de exemplo; pesquisa do Procon-SP, se sair antes", estado="Novo"),
 dict(id="m23", dia=23, mes=3, tipo="story", tam="13 s", tema="Exterior", titulo="Responda de cabeça: rendeu 10% em dólar. Em reais, mais ou menos?",
      texto="A resposta depende do câmbio, e o exemplo mostra os dois lados.",
      mec=["responder"], site="Remessas", fonte="Conta própria, com a PTAX", estado="Novo"),
 dict(id="m24", dia=24, mes=3, tipo="car", tam="7 slides", tema="IR", titulo="Ganha até R$ 5 mil? O que muda no seu IR em 2027",
      texto="A isenção vale desde janeiro de 2026, e a primeira declaração com ela é a de 2027. O que a lei diz, com exemplos, e quem ainda precisa declarar.",
      mec=["mandar", "salvar", "busca"], site="Exportar: os rendimentos do ano", fonte="Lei 15.270/2025; Receita Federal", estado="Fecha quando a Receita divulgar as regras (em 2026 foi em 16/03)"),
 dict(id="m27", dia=27, mes=3, tipo="reel", tam="15 s", tema="Consumidor", dest="Funcionalidade", titulo="Remédio tem semana certa para subir",
      texto="Todo ano, no fim de março, sai o teto do reajuste. Em 2026 foi de até 3,81%. Quanto foi a sua farmácia em 12 meses? A busca de Transações soma, e é ela que aparece no vídeo.",
      mec=["mandar"], site="Transações: busca e soma", fonte="Anvisa, CMED", estado="Cita 2026; o índice de 2027 sai por volta de 31/03"),
 dict(id="m30", dia=30, mes=3, tipo="story", tam="13 s", tema="Consumidor", titulo="Responda de cabeça: o reajuste do remédio é aumento ou teto?",
      texto="É teto: fabricante e farmácia podem cobrar menos.",
      mec=["responder"], site="Nenhuma", fonte="Anvisa, CMED", estado="Novo"),
 dict(id="m31b", dia=31, mes=3, tipo="car", tam="6 slides", tema="Fechamento", dest="Premium", titulo="Trimestre fechado: 3 telas do Premium para ler o seu começo de ano",
      texto="Relatórios, Comparar e Diagnóstico com o período de janeiro a março da conta de exemplo. É o post do Premium de março.",
      mec=["salvar", "comentar"], site="Relatórios, Comparar e Diagnóstico (Premium)", fonte="Sem dado externo", estado="Novo em 16/12. Era 1º trimestre fechou: 3 números, agora com as telas do Premium"),
 # ---------------- ABRIL ----------------
 dict(id="a01", dia=1, mes=4, tipo="reel", tam="15 s", tema="Educação", titulo="Verdade ou mentira? 3 frases sobre dinheiro",
      texto="Dia 1º de abril. Três frases e três respostas, com a lei ao lado: preço menor no Pix, tarifa do Pix e os cinco anos do cadastro negativo.",
      mec=["comentar", "mandar"], site="Nenhuma: fecha com o site", fonte="Lei 13.455/2017; Banco Central; Código de Defesa do Consumidor, art. 43", estado="Cada frase conferida na fonte na produção"),
 dict(id="a03", dia=3, mes=4, tipo="car", tam="7 slides", tema="Exterior", dest="Funcionalidade", titulo="Lá fora ou CDI: quem ganhou?",
      texto="O mesmo dinheiro, dois caminhos, do primeiro envio até hoje, bruto e líquido de imposto. É a comparação que o site faz em Remessas.",
      mec=["mandar", "comentar"], site="Remessas, Contra o CDI (Premium)", fonte="Banco Central (CDI); Lei 14.754/2023", estado="Números na produção"),
 dict(id="a05", dia=5, mes=4, tipo="reel", tam="12 s", tema="IR", titulo="IR: simplificado ou completo? A conta em 12 segundos",
      texto="O desconto de 20%, que tem teto, contra a soma das suas deduções.",
      mec=["salvar", "busca"], site="Transações por categoria: Saúde e Educação somadas", fonte="Receita Federal", estado="Depende das regras de 2027"),
 dict(id="a06", dia=6, mes=4, tipo="story", tam="13 s", tema="IR", titulo="Responda de cabeça: a pré-preenchida pode ser enviada sem conferir?",
      texto="Não: quem responde pelos dados é quem declara. Leva ao carrossel de quarta.",
      mec=["responder"], site="Nenhuma", fonte="Receita Federal", estado="Depende das regras de 2027"),
 dict(id="a07", dia=7, mes=4, tipo="car", tam="6 slides", tema="IR", titulo="Pré-preenchida: 5 conferências antes de enviar",
      texto="Rendimentos, despesas médicas, saldos de 31/12, dependentes e a conta da restituição.",
      mec=["salvar", "mandar"], site="Contas e carteiras: os saldos de 31/12", fonte="Receita Federal", estado="Depende das regras de 2027"),
 dict(id="a09", dia=9, mes=4, tipo="reel", tam="15 s", tema="Novidade", dest="Funcionalidade", titulo="IPCA de março saiu. E a sua inflação?",
      texto="A segunda edição da série mensal.",
      mec=["comentar"], site="Inflação pessoal (Premium)", fonte="IBGE", estado="Número no dia da divulgação. Data a confirmar no calendário do IBGE"),
 dict(id="a11", dia=11, mes=4, tipo="car", tam="6 slides", tema="Exterior", titulo="Compra em dólar no cartão: o que vem na fatura",
      texto="O câmbio que vale, o IOF de 3,5% e a margem do banco, numa compra de US$ 100.",
      mec=["mandar", "salvar"], site="Fatura em PDF importada, com a compra em dólar", fonte="Banco Central; Decreto 6.306/2007", estado="Regra do câmbio conferida no Banco Central na produção"),
 dict(id="a12", dia=12, mes=4, tipo="reel", tam="12 s", tema="Cartão", dest="Funcionalidade", titulo="Comprou um dia depois de a fatura fechar? Até 40 dias para pagar",
      texto="O melhor dia de compra em 12 segundos, com o fechamento e o vencimento do cartão de exemplo.",
      mec=["salvar", "mandar"], site="Cartões: fechamento e vencimento", fonte="Conta própria", estado="Novo"),
 dict(id="a13", dia=13, mes=4, tipo="story", tam="13 s", tema="IR", titulo="Responda de cabeça: ações compradas por R$ 10 mil valem R$ 15 mil. Quanto vai na declaração?",
      texto="Vai o custo de compra. Leva ao carrossel de quarta.",
      mec=["responder"], site="Nenhuma", fonte="Receita Federal", estado="Conferir com as Perguntas e Respostas de 2027"),
 dict(id="a14", dia=14, mes=4, tipo="car", tam="7 slides", tema="IR", titulo="Bens e direitos: 5 erros que dão trabalho",
      texto="Valor de mercado no lugar do custo, saldo esquecido, conta lá fora sem converter, financiamento pelo total e bem vendido que continua na lista.",
      mec=["salvar", "mandar", "busca"], site="Contas e carteiras e Remessas", fonte="Receita Federal", estado="Conferir com as Perguntas e Respostas de 2027"),
 dict(id="a16", dia=16, mes=4, tipo="reel", tam="20 s", tema="Exterior", dest="Funcionalidade", titulo="Rendeu em euro. Perdeu em reais.",
      texto="Roteiro aprovado em outubro e fora da fila desde dezembro. Regravado no site novo, com os números de abril.",
      mec=["mandar"], site="Remessas, por moeda (Premium)", fonte="Banco Central (PTAX)", estado="Roteiro pronto; regravar"),
 dict(id="a18", dia=18, mes=4, tipo="car", tam="6 slides", tema="Calculadoras", titulo="Seu salário acompanhou a inflação?",
      texto="O salário de cinco anos atrás corrigido pelo IPCA até hoje. Se o de hoje é menor, compra menos. A conta fica pronta num link das Calculadoras.",
      mec=["comentar", "mandar"], site="Calculadoras, Corrigir valor", fonte="IBGE (IPCA), pelos índices do Banco Central", estado="Número fechado com o IPCA mais recente"),
 dict(id="a19", dia=19, mes=4, tipo="reel", tam="12 s", tema="IR", titulo="Restituição: quem recebe primeiro?",
      texto="A ordem de prioridade e as datas dos lotes. No site, a restituição entra como receita prevista.",
      mec=["salvar", "busca"], site="Pendentes: a restituição como receita prevista", fonte="Receita Federal", estado="Depende das regras de 2027"),
 dict(id="a20b", dia=20, mes=4, tipo="story", tam="13 s", tema="Exterior", titulo="Responda de cabeça: US$ 1.000 comprados a R$ 5,00 e o dólar a R$ 5,50. Quanto é só câmbio?",
      texto="São R$ 500, sem contar o rendimento. Dia 21 é feriado e fica sem post.",
      mec=["responder"], site="Remessas", fonte="Conta própria", estado="Novo em 16/12. Entra no lugar do Story dos dividendos"),
 dict(id="a22b", dia=22, mes=4, tipo="car", tam="7 slides", tema="Planos", dest="Premium", titulo="timtimcash Premium: o que entra no plano",
      texto="As telas que só o Premium tem, uma por slide, e o preço no fim: Relatórios e Diagnóstico, Comparar, Simulação futura, Remessas ao exterior e Inflação pessoal. É o post do Premium de abril.",
      mec=["salvar", "mandar"], site="Planos e as telas do Premium", fonte="Sem dado externo", estado="Novo em 16/12. Entra no lugar de Dividendos dos EUA, que fica na reserva até a fonte oficial fechar"),
 dict(id="a24", dia=24, mes=4, tipo="reel", tam="12 s", tema="Novidade", dest="Funcionalidade", titulo="Você ainda digita a fatura do cartão linha por linha?",
      texto="A fatura em PDF num corte novo e curto: o arquivo entra e as compras saem com categoria.",
      mec=["comentar", "mandar"], site="Importar, aba Fatura", fonte="Sem dado externo", estado="Novo"),
 dict(id="a26", dia=26, mes=4, tipo="car", tam="6 slides", tema="Dia das Mães", dest="Funcionalidade", titulo="Dia das Mães: o teto antes da loja",
      texto="Um limite para a categoria Presentes antes da primeira compra. A ideia saiu da fila em dezembro e volta nova para maio.",
      mec=["mandar"], site="Orçamentos, Definir limites", fonte="Sem dado externo", estado="Novo"),
 dict(id="a27", dia=27, mes=4, tipo="story", tam="13 s", tema="Exterior", titulo="Responda de cabeça: rendimento lá fora paga 15% ou a tabela do salário?",
      texto="Paga 15% na declaração anual. Leva ao Reel de quarta.",
      mec=["responder"], site="Nenhuma", fonte="Lei 14.754/2023", estado="Novo"),
 dict(id="a28", dia=28, mes=4, tipo="reel", tam="12 s", tema="IR", titulo="IR: falta 1 mês. 3 coisas para fazer hoje",
      texto="Para quem ainda não começou: juntar os informes, conferir a pré-preenchida e escolher a conta da restituição.",
      mec=["salvar", "mandar"], site="Exportar", fonte="Receita Federal", estado="Depende do prazo de 2027 (em 2026 acabou em 29/05)"),
 dict(id="a30", dia=30, mes=4, tipo="car", tam="7 slides", tema="Fechamento", titulo="4 datas de maio que mexem no seu dinheiro",
      texto="A série das datas do mês: Dia das Mães, o fim do prazo do IR, o primeiro lote da restituição e o feriado.",
      mec=["salvar"], site="Pendentes", fonte="Receita Federal; portaria dos feriados de 2027", estado="Depende das regras de 2027"),
]
if __name__ == "__main__":
    import datetime, collections
    c = collections.Counter((i["mes"], i["tipo"]) for i in ITENS); print(dict(c))
    for m in (3, 4):
        g = [i for i in ITENS if i["mes"] == m and i["tipo"] != "story"]
        seq = "".join("C" if i["tipo"] == "car" else "R" for i in g); print(m, len([i for i in ITENS if i["mes"] == m]), seq, "alterna" if all(a != b for a, b in zip(seq, seq[1:])) else "NAO ALTERNA")
        fds = collections.defaultdict(list)
        for i in g:
            d = datetime.date(2027, m, i["dia"])
            if d.weekday() >= 5: fds[d.isocalendar()[1]].append(i["dia"])
        print("  fins de semana com post:", dict(fds))
        print("  terças de Story:", [i["dia"] for i in ITENS if i["mes"] == m and i["tipo"] == "story"], [datetime.date(2027, m, i["dia"]).weekday() for i in ITENS if i["mes"] == m and i["tipo"] == "story"])
    import re
    for m in (3, 4):
        sem = collections.defaultdict(list)
        for i in ITENS:
            if i["mes"] == m and i.get("dest"):
                d = datetime.date(2027, m, i["dia"]); sem[d.isocalendar()[1]].append(f'{i["dia"]:02d} {i["dest"][:4]}')
        todas = sorted({datetime.date(2027, m, i["dia"]).isocalendar()[1] for i in ITENS if i["mes"] == m})
        print("  destaque do site por semana:", {w: sem.get(w, []) for w in todas})
    t = " ".join(i["titulo"] + i["texto"] + i["estado"] + i["site"] + i["fonte"] for i in ITENS)
    print("travessões:", re.findall(r"[—–]", t), "| app:", re.findall(r"\bapp\b|aplicativo", t, re.I))
