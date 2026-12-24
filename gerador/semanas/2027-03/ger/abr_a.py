# -*- coding: utf-8 -*-
"""Carrosséis de abril de 2027, parte A: 07/04 (pré-preenchida), 11/04 (compra em dólar no cartão), 14/04 (bens e direitos) e 30/04 (4 datas de maio).
python3 abr_a.py [pasta ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *

P07 = "2027-04-07_pre-preenchida-5-conferencias"
P11 = "2027-04-11_compra-em-dolar-no-cartao"
P14 = "2027-04-14_bens-e-direitos-5-erros"
P30 = "2027-04-30_4-datas-de-maio"
P19R = "2027-04-19_reel-restituicao-quem-recebe-primeiro"
it = lambda ip, t, s_, n, ult=False: item(ip, t, s_, ultimo=ult, n=n, tam_t=41, tam_s=31, pad=34)


# ================================================================ 07/04 · Pré-preenchida: 5 conferências antes de enviar (verde)
CONF = ["Rendimentos", "Despesas médicas", "Dependentes", "Bens e saldos", "Onde receber"]
PRE_2026 = "59,8%"       # Receita Federal / Agência Gov, 01/06/2026: 59,8% das declarações entregues foram pré-preenchidas


def post_07():
    T = 6
    linhas = "".join(f"""<div style='display:flex;align-items:center;gap:22px;padding:17px 0;{'' if i == 4 else f'border-bottom:2px solid {FIO};'}'>
  <div style='width:56px;height:56px;border-radius:16px;border:3px solid {BRAND};display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(I_CHECK, 34, BRAND, 3)}</div>
  <span class='big' style='font-size:36px;color:{MUTED};width:34px'>{i + 1}</span><span style='font-size:38px;font-weight:700;letter-spacing:-.03em;color:{INK}'>{t}</span></div>""" for i, t in enumerate(CONF))
    s = [capa("verde", f"""<div class='eyebrow'>Imposto de Renda 2027</div>
<div class='h1' style='font-size:100px'>Pré-preenchida: <span style='color:{SOFT};white-space:nowrap'>5 conferências</span> antes de enviar.</div>
<div style='background:#fff;border-radius:30px;padding:12px 38px;margin-top:48px' class='sombra'>{linhas}</div>""", 1, T)]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Por que conferir</div>
<div class='h2'>Ela vem pronta. Não vem conferida.</div>
<div class='visual' style='margin-top:44px'>{cartao(f'''<div style='display:flex;align-items:center;gap:34px'><div class='big' style='font-size:140px;line-height:.95;color:{BRAND_DARK};flex:none'>{PRE_2026}</div>
  <div style='font-size:31px;line-height:1.3;color:{MUTED}'>das declarações de 2026 começaram pela pré-preenchida.</div></div>''', pad='36px 40px')}
{faixa(I_ALERT, "Os dados vêm de empresas, bancos, médicos e planos de saúde. Se alguém informou errado, o erro vem junto, e conferir continua sendo com você.", tam=31)}
{fonte("Receita Federal.")}</div>""", 2, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Conferências 1 e 2</div>
<div class='h2'>O que entrou e o que deduz.</div>
<div class='visual' style='margin-top:44px'>{cartao(it(None, "Rendimentos", "Compare cada fonte pagadora com o informe. Faltou alguma? Inclua.", 1)
    + it(None, "Despesas médicas", "Confira o valor e o paciente de cada recibo. Tire o que o plano reembolsou.", 2, True), pad="14px 40px")}</div>""", 3, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Conferências 3 e 4</div>
<div class='h2'>Quem depende de você e o que você tem.</div>
<div class='visual' style='margin-top:44px'>{cartao(it(None, "Dependentes", "O CPF e a renda de cada um. O mesmo dependente só entra em uma declaração.", 3)
    + it(None, "Bens e saldos", "Saldos de 31/12 pelo informe do banco. Inclua o que você comprou ou vendeu no ano.", 4, True), pad="14px 40px")}</div>""", 4, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Conferência 5</div>
<div class='h2'>Onde a restituição vai cair.</div>
<div class='visual' style='margin-top:44px'>{cartao(it(None, "Conta ou Pix, no seu CPF", "Conta em seu nome ou Pix com a chave CPF. E-mail, telefone ou chave aleatória não servem.", 5, True), pad="14px 40px")}
{faixa(I_CLOCK, "Em 2026, quem usou a pré-preenchida e escolheu o Pix entrou antes na fila da restituição.", SOFT, BRAND_DARK, tam=31)}
{fonte("Receita Federal, regras de 2026 e perguntas frequentes.")}</div>""", 5, T))
    s.append(fechamento_verde("Confira os 5. Depois, envie.",
                              "Exporte o ano e compare com o que veio preenchido. Exportar no timtimcash, no plano Grátis.", 6, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 11/04 · Compra em dólar no cartão: o que vem na fatura (papel)
USD, TAXA = D("100"), D("5.90"); EM_REAIS = USD * TAXA; IOF = q2(EM_REAIS * D("0.035")); TOTAL = EM_REAIS + IOF
assert EM_REAIS == D("590.00") and IOF == D("20.65") and TOTAL == D("610.65")


def post_11():
    T = 6
    def campo(rot, v, forte=False):
        return f"<div style='flex:1'><div style='font-size:22px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>{rot}</div><div class='big' style='font-size:{44 if forte else 36}px;margin-top:6px;color:{BRAND_DARK if forte else INK}'>{v}</div></div>"
    linha_fat = f"""<div style='background:#fff;border:2px solid {FIO};border-radius:30px;padding:28px 36px 30px;margin-top:50px' class='sombra'>
  <div style='display:flex;justify-content:space-between;align-items:center;padding-bottom:16px;border-bottom:2px dashed {FIO}'>
    <div style='display:flex;align-items:center;gap:16px'>{svg_icone(I_GLOBO, 42, INK, 2)}<span style='font-size:31px;font-weight:700;letter-spacing:-.02em'>12/04 · LOJA ONLINE US</span></div>
    <span style='font-size:24px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>EXEMPLO</span></div>
  <div style='display:flex;gap:18px;padding-top:22px'>{campo('VALOR', 'US$ 100,00')}{campo('TAXA DO DIA', 'R$ 5,90')}{campo('EM REAIS', reais(EM_REAIS), True)}</div>
  <div style='display:flex;justify-content:space-between;align-items:baseline;margin-top:20px;padding-top:18px;border-top:2px dashed {FIO}'><span style='font-size:30px;font-weight:600;color:{CORAL_TXT}'>IOF de 3,5%</span><span class='big' style='font-size:38px;color:{CORAL_FORTE}'>{reais(IOF)}</span></div></div>"""
    s = [capa("papel", f"""<div class='eyebrow'>Cartão internacional</div>
<div class='h1' style='font-size:98px'>Compra em dólar no cartão: <span style='color:{BRAND_DARK}'>o que vem na fatura.</span></div>{linha_fat}""", 1, T)]
    def info(n, t, sub, ult=False):
        return item(None, t, sub, ultimo=ult, n=n, tam_t=38, tam_s=29, pad=24)
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>O que a fatura mostra</div>
<div class='h2'>Cada compra, 4 informações.</div>
<div class='visual' style='margin-top:40px'>{cartao(info(1, "A data e o valor na moeda da compra", "em dólar, euro ou outra") + info(2, "O valor em dólar", "quando a compra foi em outra moeda")
    + info(3, "A taxa de conversão", "do dólar para o real, no dia do gasto") + info(4, "O valor em reais", "o que você vai pagar", True), pad="8px 40px")}
{fonte("Banco Central, Resolução BCB 277/2022.")}</div>""", 2, T))
    def ponto(t, sub, cor):
        return f"<div style='flex:1;text-align:center'><div style='width:34px;height:34px;border-radius:50%;background:{cor};margin:0 auto;border:6px solid #fff;box-shadow:0 0 0 2px {cor}'></div><div style='font-size:31px;font-weight:700;letter-spacing:-.02em;margin-top:16px'>{t}</div><div style='font-size:25px;color:{MUTED};margin-top:4px'>{sub}</div></div>"
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Desde março de 2020</div>
<div class='h2'>A taxa é a do dia da compra.</div>
<div class='p' style='margin-top:22px;font-size:37px'>O valor em reais fica definido no dia do gasto e não muda até o vencimento.</div>
<div class='visual' style='margin-top:40px'>{cartao(f'''<div style='position:relative;padding-top:6px'><div style='position:absolute;left:16.6%;right:16.6%;top:22px;height:4px;background:{FIO}'></div>
  <div style='display:flex;position:relative'>{ponto('Compra', 'a taxa do dia vale', BRAND)}{ponto('Fechamento', 'não muda mais', CINZA_ESCURO)}{ponto('Vencimento', 'não muda mais', CINZA_ESCURO)}</div></div>''', pad='34px 30px 36px')}
{faixa(I_CLOCK, "O banco publica a taxa de cada dia até as 10h do dia seguinte, e guarda o histórico.", SOFT, BRAND_DARK, tam=31)}
{fonte("Banco Central, Resolução BCB 277/2022.")}</div>""", 3, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>A conta completa</div>
<div class='h2'>Some o IOF: 3,5%.</div>
<div class='visual' style='margin-top:44px'><div class='card' style='padding:32px 46px 34px'>
  <div style='display:flex;justify-content:space-between;align-items:baseline;padding-bottom:20px;border-bottom:2px solid {FIO}'><span style='font-size:33px;font-weight:600;color:{MUTED}'>US$ 100 × R$ 5,90</span><span class='big' style='font-size:50px'>{reais(EM_REAIS)}</span></div>
  <div style='display:flex;justify-content:space-between;align-items:baseline;padding:20px 0;border-bottom:2px solid {FIO}'><span style='font-size:33px;font-weight:600;color:{CORAL_TXT}'>+ IOF de 3,5%</span><span class='big' style='font-size:50px;color:{CORAL_FORTE}'>{reais(IOF)}</span></div>
  <div style='display:flex;justify-content:space-between;align-items:baseline;padding-top:24px'><span style='font-size:38px;font-weight:700'>Total</span><span class='big' style='font-size:84px'>{reais(TOTAL)}</span></div></div>
{nota('Exemplo com taxa de conversão de R$ 5,90, sem outras tarifas.')}
{fonte("Decreto 6.306/2007, art. 15-B, com o Decreto 12.499/2025.")}</div>""", 4, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Antes de viajar</div>
<div class='h2' style='font-size:78px'>A taxa do cartão<br>não é a do noticiário.</div>
<div class='p' style='margin-top:22px;font-size:37px'>Cada banco tem a sua taxa de conversão, e ela muda todo dia.</div>
<div class='visual' style='margin-top:40px'>{cartao(item(I_LUPA, "Onde ver", "No site ou no aplicativo do seu banco, que publica a taxa de cada dia.", tam_t=41, tam_s=31, pad=34)
    + item(I_SETAS, "O que comparar", "A taxa do seu cartão com a de outras formas de levar dinheiro, sempre com o IOF.", ultimo=True, tam_t=41, tam_s=31, pad=34), pad="14px 40px")}</div>""", 5, T))
    s.append(fechamento_verde("Leia cada linha em dólar.",
                              "Importe a fatura em PDF no timtimcash e veja cada compra na sua data. No plano Grátis, uma importação por mês.", 6, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 14/04 · Bens e direitos: 5 erros que dão trabalho (verde)
ERROS = [("Atualizar pelo valor de mercado.", "o preço de hoje do imóvel ou do carro", "o valor que você pagou, sem correção", "Receita Federal, perguntas frequentes · Lei 9.249/1995, art. 17."),
         ("Usar o saldo de hoje.", "o que está na conta no dia de declarar", "o saldo de 31 de dezembro de 2026", "Receita Federal, Perguntas e Respostas IRPF 2026."),
         ("Digitar o saldo de cabeça.", "um valor aproximado", "o número do informe do banco, centavo por centavo", "IN SRF 698/2006 (informe dos bancos)."),
         ("Esquecer os bens do dependente.", "só os bens no seu nome", "os seus e os de cada dependente", "Receita Federal, perguntas frequentes do IRPF."),
         ("Converter pelo dólar de hoje.", "o câmbio do dia da declaração", "o dólar de venda da data: da compra, no bem; de 31/12, no saldo", "Receita Federal, Perguntas e Respostas IRPF 2026, perguntas 469 e 479.")]


def post_14():
    T = 7
    def linha_(rot, v, certo):          # o erro 1, na capa: o valor de hoje riscado e o que foi pago
        return f"""<div style='display:flex;align-items:center;gap:26px;margin-top:{28 if certo else 32}px;padding:22px 28px;border-radius:26px;background:{SOFT if certo else VERMELHO_SUAVE}'>
  <div style='width:76px;height:76px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(I_CHECK if certo else I_X, 44, BRAND_DARK if certo else CORAL_FORTE, 3)}</div>
  <span style='flex:1;font-size:36px;font-weight:600;color:{BRAND_DEEP if certo else CORAL_FORTE}'>{rot}</span>
  <b class='big' style='font-size:80px;line-height:1;position:relative;color:{BRAND_DEEP if certo else CORAL_FORTE}'>{v}{'' if certo else f"<i style='position:absolute;left:-8px;right:-8px;top:52%;height:7px;border-radius:4px;background:{CORAL};transform:rotate(-3deg)'></i>"}</b></div>"""
    s = [capa("verde", f"""<div class='eyebrow'>Imposto de Renda 2027</div>
<div class='h1' style='font-size:104px'>Bens e direitos: <span style='color:{SOFT};white-space:nowrap'>5 erros</span> que dão trabalho.</div>
<div style='background:#fff;border-radius:36px;padding:34px 44px 40px' class='sombra'>
  <div style='display:flex;align-items:center;gap:24px;padding-bottom:26px;border-bottom:2px solid {FIO}'>{azulejo(I_CASA, 92, 52)}<span style='flex:1;font-size:40px;font-weight:700;letter-spacing:-.03em;color:{INK}'>Apartamento</span><span style='font-size:23px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>EXEMPLO</span></div>
  {linha_('hoje vale', 'R$ 480 mil', False)}{linha_('você pagou', 'R$ 320 mil', True)}</div>""", 1, T)]
    for i, (titulo, errado, certo, fnt) in enumerate(ERROS, 1):
        def lado(rot, txt, fundo, cor_rot, ic, cor_ic):
            return f"""<div style='background:{fundo};border-radius:26px;padding:30px 34px;display:flex;gap:24px;align-items:flex-start;margin-top:18px'>
  <div style='width:60px;height:60px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(ic, 34, cor_ic, 2.8)}</div>
  <div><div style='font-size:24px;font-weight:700;letter-spacing:.12em;color:{cor_rot}'>{rot}</div><div style='font-size:39px;font-weight:600;letter-spacing:-.025em;line-height:1.22;margin-top:8px;text-wrap:balance'>{txt}</div></div></div>"""
        s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Erro {i} de 5</div>
<div class='h2'>{titulo}</div>
<div class='visual' style='margin-top:30px'>{lado('NÃO VAI', errado, VERMELHO_SUAVE, CORAL_TXT, I_X, CORAL_FORTE)}{lado('O QUE VAI', certo, SOFT, BRAND_DEEP, I_CHECK, BRAND_DARK)}
{fonte(fnt)}</div>""", i + 1, T))
    s.append(fechamento_verde("Custo, 31/12 e informe na mão.",
                              "Exporte o ano e confira os números. Exportar no timtimcash, no plano Grátis.", 7, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 30/04 · 4 datas de maio que mexem no seu dinheiro (tinta)
DATAS = [("09/05", "domingo", "Dia das Mães", "Defina o teto antes de ir à loja. Presente parcelado continua nas faturas de junho e julho.", "Segundo domingo de maio."),
         ("fim de maio", "em 2026, 29/05", "Prazo da declaração do IR", "Depois do prazo, a multa mínima é de R$ 165,74 e pode chegar a 20% do imposto devido.", "Receita Federal, regras de 2026. A data de 2027 sai com as regras do ano."),
         ("31/05", "segunda-feira", "Declaração anual do MEI", "A DASN-SIMEI é de todo MEI, mesmo sem faturamento no ano. Em atraso, a multa mínima é de R$ 50.", "Receita Federal."),
         ("fim de maio", "em 2026, 29/05", "1º lote da restituição", "Em 2026 foram 4 lotes, de maio a agosto. Recebe antes quem tem prioridade e quem entregou antes.", "Receita Federal, regras de 2026.")]


def post_30():
    T = 7
    import calendar
    cal = calendar.Calendar(firstweekday=0).monthdayscalendar(2027, 5)
    assert cal[0][5] == 1 and cal[1][6] == 9 and cal[5][0] == 31
    def cel(d):
        if not d: return "<div></div>"
        forte = d in (9, 31); leve = d in (28, 29, 30)
        fundo = MENTA if forte else ("#1F3A2C" if leve else TINTA_2); cor = INK if forte else ("#fff" if leve else DARK_TEXTO)
        return f"<div style='height:78px;border-radius:18px;background:{fundo};display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:{700 if forte or leve else 500};color:{cor}'>{d}</div>"
    cab = "".join(f"<div style='text-align:center;font-size:22px;font-weight:700;letter-spacing:.1em;color:{DARK_TEXTO}'>{x}</div>" for x in "SEG TER QUA QUI SEX SÁB DOM".split())
    grade = "".join(cel(d) for sem in cal for d in sem)
    s = [capa("tinta", f"""<div class='eyebrow'>Maio de 2027</div>
<div class='h1' style='font-size:104px'><span style='color:{MENTA}'>4 datas</span> que mexem no seu dinheiro.</div>
<div style='display:grid;grid-template-columns:repeat(7,1fr);gap:10px;margin-top:46px'>{cab}{grade}</div>""", 1, T)]
    for i, (data, sub, titulo, texto, fnt) in enumerate(DATAS, 1):
        s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Data {i} de 4</div>
<div class='h2' style='font-size:80px'>{titulo}.</div>
<div class='visual' style='margin-top:40px'><div class='card' style='overflow:hidden;display:flex;align-items:stretch'>
  <div style='background:{INK};color:#fff;padding:34px 36px;width:330px;flex:none;display:flex;flex-direction:column;justify-content:center'>
    <div style='font-size:{92 if len(data) < 6 else 62}px;font-weight:700;letter-spacing:-.05em;line-height:1;color:{MENTA}'>{data}</div><div style='font-size:27px;font-weight:500;margin-top:12px;color:{DARK_TEXTO}'>{sub}</div></div>
  <div style='padding:34px 36px;font-size:34px;line-height:1.34;color:{INK};display:flex;align-items:center;text-wrap:balance'>{texto}</div></div>
{fonte(fnt)}</div>""", i + 1, T))
    c = cx(P19R)["celular-pendentes-maio.png"]
    s.append(slide_tela("No timtimcash", "Maio inteiro em Pendentes.", "O que vence e o que entra, antes de o mês começar. No exemplo, R$ 4.444,80 a pagar e a restituição prevista para o fim do mês.",
                        rec(P19R, "celular-pendentes-maio.png", c["a_pagar"][1] - 14, c["a_receber"][1] + c["a_receber"][3] + 47, largura=600, x0=14, x1=376), 6, T, tam_h=76, tam_p=35))
    s.append(fechamento_verde("Marque as 4. Comece pela primeira.",
                              "Pendentes no timtimcash. No plano Grátis, no computador ou no celular.", 7, T))
    return [sem_quebra(h) for h in s]


POSTS = {P07: post_07, P11: post_11, P14: post_14, P30: post_30}
if __name__ == "__main__":
    gerar(POSTS, sys.argv[1:])
