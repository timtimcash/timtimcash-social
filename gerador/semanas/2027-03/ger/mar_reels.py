# -*- coding: utf-8 -*-
"""Reels de março de 2027 (roteiros em dados; o motor é reel_motor.py). Os números das telas vêm das caixas medidas na captura.
python3 mar_reels.py [dd ...]         REEL_PREVIA="0.3 2 4 7 10 13" python3 mar_reels.py 03
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_motor import *
from decimal import Decimal as D, ROUND_HALF_UP

P03 = "2027-03-03_reel-100-reais-de-2017"
P07 = "2027-03-07_reel-2026-la-fora-em-dolar-e-em-reais"
P12 = "2027-03-12_reel-ipca-de-fevereiro-e-a-sua-inflacao"
P15 = "2027-03-15_reel-defeito-no-dia-80"
P19 = "2027-03-19_reel-o-que-ainda-vence-este-mes"
P22 = "2027-03-22_reel-ovo-de-pascoa-o-quilo"
P27 = "2027-03-27_reel-remedio-tem-dia-certo"
MENTA, INK, MUTED, BRAND, BRAND_DARK, BRAND_DEEP, SOFT, FIO, CORAL = A.MENTA, A.INK, A.MUTED, A.BRAND, A.BRAND_DARK, A.BRAND_DEEP, A.SOFT, A.FIO, A.CORAL
CINZA = "#8A938B"
f = lambda s: float(s.replace(".", "").replace(",", ".").replace("−", "-").replace("+", ""))


def barra(top, rot, v, casas, suf, vmax, t, cor, cor_num="#fff", larg=900, pre=""):
    return f"""<div class="x" style="top:{top}px" data-a="{t}" data-d=".3">
  <div style="display:flex;align-items:baseline;justify-content:space-between;white-space:nowrap"><span class="rt">{rot}</span>
    <b class="bn" style="font-size:92px;color:{cor_num}" data-conta="0|{v}|{casas}|{pre}|{suf}" data-a="{t + .05:.2f}" data-d=".8">0</b></div>
  <div class="trilho" style="margin-top:16px"><i style="background:{cor}" data-larg="{larg * v / vmax:.0f}" data-a="{t + .05:.2f}" data-d=".8"></i></div></div>"""


def folga(b, x=5):  # afasta o anel dos lados do texto
    return [b[0] - x, b[1], b[2] + 2 * x, b[3]]


def bx(b):          # caixa [x0, y0, x1, y1] -> [x, y, w, h]
    return [b[0], b[1], b[2] - b[0], b[3] - b[1]]


# ================================================================ 03/03 · R$ 100 de 2017: quanto valem hoje? (tinta)
def r03():
    c = caixas(P03)["celular-calculadoras-corrigir.png"]; img = tela_path(P03, "celular-calculadoras-corrigir.png")
    m = re.search(r"Os preços subiram ([\d,]+)% no período: R\$ 100,00 de (\w+/\d{4}) valem R\$ ([\d,]+) em (\w+/\d{4})", c["frase"][4]); ALTA, DE, HOJE, ATE = m.groups()
    cdi = re.search(r"CDI R\$ ([\d.,]+)", c["cdi"][4]).group(1); poup = re.search(r"Poupança R\$ ([\d.,]+)", c["poup"][4]).group(1)
    MES = {"jan": "janeiro", "fev": "fevereiro", "mar": "março", "abr": "abril", "mai": "maio", "jun": "junho", "jul": "julho", "ago": "agosto", "set": "setembro", "out": "outubro", "nov": "novembro", "dez": "dezembro"}
    de_l = f"{MES[DE[:3]]} de {DE[4:]}"; ate_l = f"{MES[ATE[:3]]} de {ATE[4:]}"
    R03.update(ALTA=ALTA, HOJE=HOJE, DE=de_l, ATE=ate_l, CDI=cdi, POUP=poup)
    return dict(pasta=P03, semente=20270303, tom=1, bpm=110,
        capa=dict(fundo="tinta", eb="Inflação", titulo="R$ 100 de 2017:<br>quanto valem hoje?", tam=120, extra=f"""
  <div class="x" style="top:960px"><div class="rt">{de_l[0].upper() + de_l[1:]}</div><div class="bn" style="font-size:150px;color:{CINZA};margin-top:6px">R$ 100</div></div>
  <div class="x" style="top:1240px"><div class="rt">Hoje, para comprar o mesmo</div><div class="bn" style="font-size:220px;color:{MENTA};margin-top:6px"><span style="font-size:.44em;letter-spacing:-.01em;margin-right:.2em">R$</span>{HOJE}</div></div>"""),
        gancho=dict(eb="Inflação", frase=f"R$ 100 de 2017. Quanto precisa <b>hoje</b> para comprar o mesmo?", extra=f"""
  <div class="x" style="top:860px"><div class="rt">{de_l[0].upper() + de_l[1:]}</div><div class="bn" style="font-size:150px;color:{CINZA};margin-top:6px">R$ 100</div></div>
  <div class="x" style="top:1130px" data-a=".3"><div class="rt">Hoje, para comprar o mesmo</div>
    <div class="bn" style="font-size:220px;color:{MENTA};margin-top:6px"><span style="font-size:.44em;letter-spacing:-.01em;margin-right:.2em">R$</span><span data-conta="100|{f(HOJE)}|2||" data-a=".4" data-d="1.4">100,00</span></div></div>
  <div class="x pq" style="top:1480px" data-a="1.6">Pelo IPCA, de {de_l} a {ate_l}.</div>"""),
        cenas=[
            dict(tipo="tela", dur=3.5, img=img, topo=655, tit="Nas Calculadoras do timtimcash: <b>Corrigir valor</b>.",
                 aneis=[([40, 720, 310, 70], .7, 2.0), ([34, c["de"][1] - 6, 322, 58], 1.9, 0)]),
            dict(tipo="tela", dur=3.9, img=img, topo=1262, tit=f"R$ 100 de 2017 pedem <b>R$ {HOJE}</b> hoje: {ALTA}% a mais.",
                 aneis=[([34, 1352, 280, 62], .6, 2.2), ([c["fator"][0] - 6, c["fator"][1], c["fator"][2] + 12, c["fator"][3]], 2.1, 0)]),
            dict(tipo="tela", dur=3.4, img=img, topo=1872, tit=f"E se tivesse rendido? No CDI, <b>R$ {cdi}</b>.",
                 aneis=[([c["cdi"][0], c["cdi"][1], c["cdi"][2], c["cdi"][3]], .6, 0)]),
        ],
        fim=("Calculadoras do timtimcash", "Grátis e sem cadastro, com os índices do Banco Central."))
R03 = {}


# ================================================================ 07/03 · 2026 lá fora: rendeu em dólar. E em reais? (tinta)
def r07():
    c = caixas(P07)["celular-remessas-dolar.png"]; img = tela_path(P07, "celular-remessas-dolar.png"); an = c["anos"]
    def ano(a):
        m = re.match(rf"{a} ([+−][\d,]+)% ([+−][\d.,]+) ([+−][\d,]+)% ([+−]R\$ [\d.,]+)", an[a][4]); return m.groups()
    u26, du26, r26, dr26 = ano("2026"); u25, du25, r25, dr25 = ano("2025")
    assert f(u26) > 0 and f(r26) > 0 and f(u25) > 0 and f(r25) < 0
    tot = re.search(r"\+US\$ ?([\d.,]+) \+([\d,]+)% em US\$.*?\+R\$ ?([\d.,]+) \+([\d,]+)% em R\$", c["topo"][4]); assert tot, c["topo"][4]
    R07.update(u26=u26, r26=r26, u25=u25, r25=r25, dr26=dr26, dr25=dr25, du26=du26, tu=tot.group(2), tr=tot.group(4))
    vmax = max(f(u26), f(r26)) * 1.12
    return dict(pasta=P07, semente=20270307, tom=-2, bpm=104,
        capa=dict(fundo="tinta", eb="Investir lá fora", titulo="2026 lá fora: rendeu em dólar. E em reais?", tam=112, extra=f"""
  <div class="x" style="top:1010px"><div class="rt">2026, em dólar</div><div class="bn" style="font-size:170px;color:{CINZA};margin-top:6px">{u26}%</div></div>
  <div class="x" style="top:1290px"><div class="rt">2026, em reais</div><div class="bn" style="font-size:230px;color:{MENTA};margin-top:6px">{r26}%</div></div>"""),
        gancho=dict(eb="Investir lá fora", frase=f"Em 2026, rendeu <b>{u26.lstrip('+')}% em dólar</b>. E em reais?", extra=
            barra(900, "Em dólar", f(u26), 1, "%", vmax, .25, CINZA, pre="+") + barra(1170, "Em reais", f(r26), 1, "%", vmax, 1.0, MENTA, MENTA, pre="+")
            + f'<div class="x pq" style="top:1440px" data-a="1.7">Carteira de exemplo. O mesmo ano, duas respostas.</div>'),
        cenas=[
            dict(tipo="tela", dur=3.8, img=img, topo=2606, tit=f"Em Remessas, cada ano em dólar e em reais. 2026: <b>{r26}% em reais</b>.",
                 aneis=[([an["2026"][0] - 6, an["2026"][1] + 6, an["2026"][2] + 12, an["2026"][3] - 40], .6, 0)]),
            dict(tipo="tela", dur=3.8, img=img, topo=2606, tit=f"2025 foi o contrário: {u25}% em dólar e <b>{r25}% em reais</b>.",
                 aneis=[([an["2025"][0] - 6, an["2025"][1] + 6, an["2025"][2] + 12, an["2025"][3] - 40], .5, 0, "coral")]),
            dict(tipo="tela", dur=3.6, img=img, topo=124, tit=f"Desde o começo: +{tot.group(2)}% em dólar, <b>+{tot.group(4)}% em reais</b>.",
                 aneis=[([24, 299, 246, 60], .6, 0)]),
        ],
        fim=("Remessas ao exterior no timtimcash Premium", "O rendimento e o câmbio, ano a ano."))
R07 = {}


# ================================================================ 12/03 · IPCA do mês saiu. E a sua inflação? (verde)
def r12(pasta=P12, semente=20270312, fundo="verde"):
    c = caixas(pasta); img = tela_path(pasta, "celular-inflacao.png")
    k0, k1, k2 = [k[0] for k in c["kpi"][:3]]
    MINHA = re.fullmatch(r"Sua inflação \| (\d+,\d\d)%", k0).group(1)
    m = re.fullmatch(r"(Acima|Abaixo) da inflação oficial \| ([+−-]\d+,\d\d) ponto", k1); LADO, DIF = m.group(1), m.group(2).lstrip("+−-")
    IPCA = re.fullmatch(r"Inflação oficial \(IPCA\) \| (\d+,\d\d)%", k2).group(1)
    assert abs(f(MINHA) - f(IPCA) - (1 if LADO == "Acima" else -1) * f(DIF)) < .006
    m = re.match(r"De (\w+) de (\d{4}) a (\w+) de (\d{4}),", c["kpi"][3][0]); MES_A, ANO_A, MES_B, ANO_B = m.groups()
    l0, l1 = c["linhas"][0], c["linhas"][1]
    g = re.match(r"([^|]+) \| [^|]+ \| \+([\d,]+) ponto \| ([\d,]+)% dos seus gastos × alta de ([\d,]+)%", l0[0]); G1, G1P, G1PESO, G1ALTA = [x.strip() for x in g.groups()]
    R12[pasta] = dict(MINHA=MINHA, IPCA=IPCA, LADO=LADO, DIF=DIF, MES_A=MES_A, ANO_A=ANO_A, MES_B=MES_B, ANO_B=ANO_B, G1=G1, G1P=G1P, G1PESO=G1PESO, G1ALTA=G1ALTA)
    vmax = max(f(MINHA), f(IPCA)) * 1.1
    cor_t = "#fff"
    return dict(pasta=pasta, semente=semente, tom=2, bpm=108,
        capa=dict(fundo=fundo, eb="Inflação pessoal", titulo=f"O IPCA de {MES_B} saiu. E a sua inflação?", tam=116, extra=f"""
  <div class="x" style="top:1010px"><div style="font-size:40px;font-weight:600;color:#fff">IPCA, em 12 meses</div><div class="bn" style="font-size:160px;color:{A.SOFT};margin-top:6px">{IPCA}%</div></div>
  <div class="x" style="top:1280px"><div style="font-size:40px;font-weight:600;color:#fff">No exemplo, com os gastos da casa</div><div class="bn" style="font-size:230px;color:#fff;margin-top:6px">{MINHA}%</div></div>"""),
        gancho=dict(eb="Inflação pessoal", frase=f"O IPCA de {MES_B} saiu. E a <b>sua</b> inflação?", extra=
            barra(900, "IPCA, em 12 meses", f(IPCA), 2, "%", vmax, .25, CINZA) + barra(1170, "No exemplo, os preços da casa", f(MINHA), 2, "%", vmax, 1.0, MENTA, MENTA)
            + f'<div class="x pq" style="top:1440px" data-a="1.7">De {MES_A} de {ANO_A} a {MES_B} de {ANO_B}. Exemplo ilustrativo.</div>'),
        cenas=[
            dict(tipo="tela", dur=3.8, img=img, topo=c["rsm"][1] - 24, tit=f"A sua inflação: <b>{MINHA}%</b>, {DIF} ponto {'acima' if LADO == 'Acima' else 'abaixo'} do IPCA.",
                 aneis=[(bx(c["kpi"][0][1:]), .6, 2.2, "", 8), (bx(c["kpi"][1][1:]), 2.1, 0, "", 8)]),
            dict(tipo="tela", dur=4.2, img=img, topo=l0[2] - 60, tit=f"De onde vem? <b>{G1}</b>: {G1PESO}% dos gastos, alta de {G1ALTA}%.",
                 aneis=[(folga(bx(l0[1:])), .6, 2.4, "", 6), (folga(bx(l1[1:])), 2.3, 0, "", 6)]),
            dict(tipo="tela", dur=3.4, img=img, topo=c["bolso"][1] + 10, tit="E o que isso muda <b>no seu bolso</b>, em reais por mês.",
                 aneis=[(bx(c["cx"][0][1:]), .6, 0, "", 10)]),
        ],
        fim=("Inflação pessoal no timtimcash Premium", "No computador ou no celular."))
R12 = {}


# ================================================================ 15/03 · Deu defeito no dia 80. Ainda tem garantia? (verde)
def regua(top, t, ate=90, marca=80, fundo_trilho="#232B24", cor=MENTA, cor_txt=DT, rotulo=True, fixo=False):
    L = 900; px = lambda d: d / 100 * L
    ticks = "".join(f'<div style="position:absolute;left:{px(d) - 60:.0f}px;top:96px;width:120px;text-align:center;font-size:30px;font-weight:600;color:{cor_txt}">{"dia " if d == 0 else ""}{d if d else "da compra"}</div>' if d else
                    f'<div style="position:absolute;left:0;top:96px;font-size:30px;font-weight:600;color:{cor_txt}">entrega</div>' for d in (0, 30, 60, 90))
    cheio = f'style="width:{px(ate):.0f}px;background:{cor}"' if fixo else f'style="background:{cor}" data-larg="{px(ate):.0f}" data-a="{t}" data-d="1.1"'
    ponto = (f'<div {"" if fixo else f"data-a={t + .9:.2f} data-pop=1"} style="position:absolute;left:{px(marca) - 46:.0f}px;top:-12px;width:92px;height:92px;border-radius:50%;background:#fff;border:10px solid {CORAL};'
             f'display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:700;color:{INK}">{marca}</div>') if marca else ""
    return f"""<div class="x" style="top:{top}px;height:150px"><div style="position:relative;height:68px;border-radius:34px;background:{fundo_trilho};overflow:hidden"><i {cheio} class="rg" ></i></div>{ponto}{ticks}</div>"""


def r15():
    c = caixas(P15)["celular-transacoes-2-busca.png"]; img = tela_path(P15, "celular-transacoes-2-busca.png")
    assert "Liquidificador" in c["item"][4] and "289,90" in c["item"][4] and "8 de março" in c["dia"][4]
    css = ".rg{display:block;height:100%;border-radius:34px;width:0}"
    return dict(pasta=P15, semente=20270315, tom=-1, bpm=112, css=css,
        capa=dict(fundo="verde", eb="Dia do Consumidor", titulo="Deu defeito<br>no dia 80. Ainda<br>tem garantia?", tam=116,
                  extra=regua(1130, 0, fundo_trilho=A.BRAND_DARK, cor="#fff", cor_txt="#fff", fixo=True)
                  + f'<div class="x" style="top:1330px;font-size:44px;font-weight:600;color:#fff;letter-spacing:-.02em">Produto durável: 90 dias para reclamar.</div>'),
        gancho=dict(eb="Dia do Consumidor", frase="Deu defeito no <b>dia 80</b>. Ainda tem garantia?", extra=regua(980, .3, ate=80) +
                    '<div class="x pq" style="top:1200px" data-a="1.5">Dias contados da entrega do produto.</div>'),
        cenas=[
            dict(tipo="quadro", dur=3.8, tit="Tem. Produto durável:<br><b>90 dias</b> para reclamar.", html=
                 regua(640, .3, fundo_trilho=FIO, cor=BRAND, cor_txt=MUTED) + f"""
  <div class="x card" style="top:860px;padding:36px 40px" data-a=".8"><div style="font-size:30px;font-weight:700;letter-spacing:.12em;color:{MUTED}">PRAZO PARA RECLAMAR</div>
    <div style="display:flex;gap:40px;margin-top:20px"><div><div class="bn" style="font-size:110px;color:{BRAND_DARK}">90 dias</div><div class="pq" style="margin-top:8px">produto durável</div></div>
    <div><div class="bn" style="font-size:110px;color:{INK}">30 dias</div><div class="pq" style="margin-top:8px">não durável</div></div></div></div>
  <div class="x pq" style="top:1230px" data-a="1.4">Em defeito escondido, o prazo conta do dia em que ele aparece.</div>
  <div class="x pq" style="top:1500px;font-size:28px" data-a="1.4"><b style="color:{INK}">Fonte:</b> Código de Defesa do Consumidor, art. 26.</div>"""),
            dict(tipo="quadro", dur=3.8, tit="E a garantia da loja <b>soma</b> com a da lei.", html=f"""
  <div class="x" style="top:620px" data-a=".3"><div class="rt">Garantia da lei</div><div style="margin-top:14px;height:120px;width:330px;border-radius:30px;background:{BRAND};color:#fff;display:flex;align-items:center;padding:0 34px;font-size:52px;font-weight:700;letter-spacing:-.03em">90 dias</div></div>
  <div class="x" style="top:840px" data-a=".9"><div class="rt">+ garantia do fabricante ou da loja</div><div style="margin-top:14px;height:120px;width:900px;border-radius:30px;background:{SOFT};color:{BRAND_DEEP};display:flex;align-items:center;padding:0 34px;font-size:52px;font-weight:700;letter-spacing:-.03em">o prazo do termo de garantia</div></div>
  <div class="x card" style="top:1100px;padding:34px 40px" data-a="1.5"><div style="font-size:42px;font-weight:600;letter-spacing:-.025em;line-height:1.25">A garantia do contrato é complementar à legal. Ela tem de vir por escrito.</div></div>
  <div class="x pq" style="top:1500px;font-size:28px" data-a="1.5"><b style="color:{INK}">Fonte:</b> Código de Defesa do Consumidor, art. 50.</div>"""),
            dict(tipo="tela", dur=3.8, img=img, topo=330, tit="Qual foi a data da compra? <b>A busca acha.</b>",
                 aneis=[([30, c["busca"][1] - 5, 330, 48], .5, 1.7), ([c["dia"][0] + 4, c["dia"][1], c["dia"][2] - 8, c["item"][1] + c["item"][3] - c["dia"][1]], 1.6, 0)]),
        ],
        fim=("Transações no timtimcash", "No plano Grátis, no computador ou no celular."))


# ================================================================ 19/03 · O que ainda vence este mês? (papel)
def r19():
    c = caixas(P19)["celular-pendentes-19-03.png"]; img = tela_path(P19, "celular-pendentes-19-03.png")
    m = re.search(r"A pagar R\$ ?([\d.,]+) (\d+) transações", c["a_pagar"][4]); TOTAL, N = m.groups(); assert TOTAL == "1.142" and N == "4"
    contas = [("20/03", "Armazenamento na nuvem", "42,00", c["nuvem"]), ("23/03", "Revisão do carro", "480,00", c["revisao"]), ("25/03", "Dentista", "260,00", c["dentista"]), ("27/03", "Notebook (5/10)", "360,00", c["notebook"])]
    for d, n, v, b in contas: assert v in b[4] and n.split(" (")[0] in b[4], (n, b[4])
    assert abs(sum(f(v) for _, _, v, _ in contas) - 1142) < .01
    R19.update(TOTAL=TOTAL)
    def chip(i, d, n, v, escuro=True):
        fundo = "#192019" if escuro else "#fff"; borda = "#262E27" if escuro else FIO; cor = "#fff" if escuro else INK; sub = DT if escuro else MUTED
        return (f'<div class="x" style="top:{880 + i * 132}px;height:112px;border-radius:28px;background:{fundo};border:2px solid {borda};display:flex;align-items:center;padding:0 34px;gap:26px" {"data-a=" + str(round(.2 + i * .28, 2)) if escuro else ""}>'
                f'<span style="font-size:36px;font-weight:700;color:{MENTA if escuro else BRAND_DARK};width:120px">{d}</span><span style="flex:1;font-size:36px;font-weight:600;color:{cor};letter-spacing:-.02em">{n}</span>'
                f'<span class="bn" style="font-size:44px;color:{cor}">R$ {v.replace(",00", "")}</span></div>')
    return dict(pasta=P19, semente=20270319, tom=0, bpm=114,
        capa=dict(fundo="papel", eb="Contas a pagar", titulo="O que ainda<br>vence este mês?", tam=114,
                  extra="".join(chip(i, d, n, v, False) for i, (d, n, v, _) in enumerate(contas)).replace("top:880px", "top:880px").replace("top:1012px", "top:1012px")
                  + f'<div class="x" style="top:1420px;display:flex;justify-content:space-between;align-items:baseline"><span class="rt">A pagar até o fim de março</span><span class="bn" style="font-size:110px;color:{BRAND_DARK}">R$ {TOTAL}</span></div>'),
        gancho=dict(eb="Contas a pagar", frase="O que ainda <b>vence</b> este mês?", estilo="top:356px", extra="".join(chip(i, d, n, v) for i, (d, n, v, _) in enumerate(contas))
                    + f'<div class="x" style="top:1430px;display:flex;justify-content:space-between;align-items:baseline" data-a="1.4"><span class="rt">A pagar</span><span class="bn" style="font-size:110px;color:{MENTA}">R$ {TOTAL}</span></div>'),
        cenas=[
            dict(tipo="tela", dur=3.4, img=img, topo=96, tit=f"Em Pendentes, a resposta: <b>R$ {TOTAL} a pagar</b>, em {N} contas.",
                 aneis=[([c["a_pagar"][0], c["a_pagar"][1], c["a_pagar"][2], c["a_pagar"][3]], .6, 0, "", 4)]),
            dict(tipo="tela", dur=4.2, img=img, topo=664, tit="Em ordem de data: <b>amanhã</b>, em 4 dias, em 6 dias.",
                 aneis=[(c["nuvem"][:4], .5, 1.6, "", 2), (c["revisao"][:4], 1.5, 2.7, "", 2), (c["dentista"][:4], 2.6, 0, "", 2)]),
            dict(tipo="tela", dur=3.4, img=img, topo=300, tit="No Premium, o aviso <b>chega por e-mail</b> no dia.",
                 aneis=[(c["email"][:4], .6, 0, "", 2)]),
        ],
        fim=("Pendentes no timtimcash", "No plano Grátis. O aviso por e-mail é do timtimcash Premium."))
R19 = {}


# ================================================================ 22/03 · Ovo de Páscoa: quanto custa o quilo? (verde)
OVO_P, OVO_G, BARRA_P, BARRA_G = D("69.90"), 350, D("7.99"), 90
OVO_KG = (OVO_P / OVO_G * 1000).quantize(D("0.01"), rounding=ROUND_HALF_UP); BARRA_KG = (BARRA_P / BARRA_G * 1000).quantize(D("0.01"), rounding=ROUND_HALF_UP)
assert OVO_KG == D("199.71") and BARRA_KG == D("88.78")
VEZES = (OVO_KG / BARRA_KG).quantize(D("0.1"), rounding=ROUND_HALF_UP); assert VEZES == D("2.2")
br = lambda v, c=2: f"{v:,.{c}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def r22():
    ovo = lambda tam, cor, cor2: (f'<svg width="{tam}" height="{tam * 1.28:.0f}" viewBox="0 0 100 128"><path d="M50 4C24 4 6 46 6 76c0 28 20 48 44 48s44-20 44-48C94 46 76 4 50 4z" fill="{cor}"/>'
                                  f'<path d="M8 70c14-10 26 10 42 0s28 10 42 0" stroke="{cor2}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M12 92c13-9 24 9 38 0s25 9 38 0" stroke="{cor2}" stroke-width="7" fill="none" stroke-linecap="round"/></svg>')
    return dict(pasta=P22, semente=20270322, tom=3, bpm=116,
        capa=dict(fundo="verde", eb="Páscoa", titulo="Ovo de Páscoa: quanto custa o quilo?", tam=120, extra=f"""
  <div class="x" style="top:1010px;display:flex;align-items:center;gap:50px">{ovo(250, "#fff", A.BRAND)}
    <div><div style="font-size:40px;font-weight:600;color:#fff">Ovo de 350 g, no exemplo</div><div class="bn" style="font-size:150px;color:#fff;margin-top:8px">R$ {br(OVO_P)}</div>
    <div style="font-size:50px;font-weight:700;color:{A.SOFT};margin-top:14px;letter-spacing:-.03em">= R$ {br(OVO_KG)} o quilo</div></div></div>"""),
        gancho=dict(eb="Páscoa", frase="Ovo de Páscoa: quanto custa <b>o quilo</b>?", extra=f"""
  <div class="x" style="top:900px;display:flex;align-items:center;gap:50px" data-a=".2">{ovo(240, MENTA, A.INK)}
    <div><div class="rt">Ovo de 350 g</div><div class="bn" style="font-size:150px;color:#fff;margin-top:8px">R$ {br(OVO_P)}</div></div></div>
  <div class="x pq" style="top:1290px" data-a="1.2">Preço de exemplo. A conta é a mesma com o seu.</div>"""),
        cenas=[
            dict(tipo="quadro", dur=3.8, tit=f"Divida o preço pelo peso: <b>R$ {br(OVO_KG)}</b> o quilo.", html=f"""
  <div class="x card" style="top:640px;padding:44px 44px 48px" data-a=".3">
    <div style="display:flex;align-items:center;gap:30px;font-size:64px;font-weight:700;letter-spacing:-.04em"><span>R$ {br(OVO_P)}</span><span style="color:{MUTED}">÷</span><span>0,350 kg</span></div>
    <div style="height:3px;background:{FIO};margin:34px 0"></div>
    <div class="rt">Preço do quilo</div><div class="bn" style="font-size:170px;color:{BRAND_DARK};margin-top:8px"><span style="font-size:.44em;margin-right:.2em;letter-spacing:-.01em">R$</span><span data-conta="0|{OVO_KG}|2||" data-a=".8" data-d="1.2">0,00</span></div></div>
  <div class="x pq" style="top:1330px" data-a="1.6">Peso em gramas? Divida por 1.000 antes: 350 g = 0,350 kg.</div>"""),
            dict(tipo="quadro", dur=4.0, tit=f"A barra do mesmo chocolate: <b>R$ {br(BARRA_KG)}</b> o quilo.", html=f"""
  <div class="x" style="top:640px" data-a=".3"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="rt">Ovo · 350 g por R$ {br(OVO_P)}</span><b class="bn" style="font-size:76px">R$ {br(OVO_KG)}</b></div>
    <div class="trilho" style="margin-top:14px"><i style="background:{CORAL}" data-larg="900" data-a=".4" data-d=".9"></i></div></div>
  <div class="x" style="top:900px" data-a="1.1"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="rt">Barra · 90 g por R$ {br(BARRA_P)}</span><b class="bn" style="font-size:76px">R$ {br(BARRA_KG)}</b></div>
    <div class="trilho" style="margin-top:14px"><i style="background:{BRAND}" data-larg="{900 * float(BARRA_KG / OVO_KG):.0f}" data-a="1.2" data-d=".9"></i></div></div>
  <div class="x card" style="top:1170px;padding:34px 40px;display:flex;align-items:center;gap:30px" data-a="2.0"><div class="bn" style="font-size:120px;color:{BRAND_DARK}">{br(VEZES, 1)}×</div>
    <div style="font-size:38px;font-weight:600;letter-spacing:-.025em;line-height:1.25">No exemplo, o quilo do ovo custa mais que o dobro do quilo da barra.</div></div>
  <div class="x pq" style="top:1500px;font-size:28px" data-a="2.0">Preços de exemplo, por quilo.</div>"""),
            dict(tipo="quadro", dur=3.2, fundo="suave", tit="O ovo tem a festa.<br><b>O quilo ajuda a escolher.</b>", html=f"""
  <div class="x" style="top:700px;font-size:64px;font-weight:700;letter-spacing:-.04em;line-height:1.12;color:{INK}" data-a=".3">Antes de comprar, olhe o peso na embalagem e faça a conta.</div>
  <div class="x" style="top:1130px;display:flex;gap:22px" data-a="1.0"><div style="flex:1;background:#fff;border-radius:30px;padding:30px 34px"><div class="rt" style="color:{MUTED}">preço</div><div class="bn" style="font-size:80px;margin-top:6px">R$</div></div>
    <div style="display:flex;align-items:center;font-size:90px;font-weight:700;color:{BRAND_DEEP}">÷</div>
    <div style="flex:1;background:#fff;border-radius:30px;padding:30px 34px"><div class="rt" style="color:{MUTED}">peso</div><div class="bn" style="font-size:80px;margin-top:6px">kg</div></div></div>"""),
        ],
        fim=("Um teto para a Páscoa", "Defina o limite em Orçamentos, no timtimcash. No plano Grátis."))


# ================================================================ 27/03 · Remédio tem dia certo para subir (papel)
TETOS_2026 = [("Nível 1", 3.81), ("Nível 2", 2.47), ("Nível 3", 1.13)]     # CMED, resolução de 30/03/2026 (Agência Gov, 31/03/2026)


def r27():
    a = caixas(P27); c = a["celular-transacoes-2027-2-busca.png"]
    i0, i1 = tela_path(P27, "celular-transacoes-2027-1-antes.png"), tela_path(P27, "celular-transacoes-2027-2-busca.png")
    m = re.search(r"(\d+) transações ?·? ?(\d+) pagas.*?somam R\$ ?([\d.]*\d,\d\d)", c["resumo"][4]); N, PAGAS, SOMA = m.groups(); assert N == "8" and SOMA == "563,50"
    R27.update(N=N, SOMA=SOMA)
    barras = "".join(f"""<div class="x" style="top:{640 + i * 190}px" data-a="{.3 + i * .35:.2f}"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="rt">{n}</span><b class="bn" style="font-size:84px">até {br(v)}%</b></div>
    <div class="trilho" style="margin-top:12px"><i style="background:{BRAND}" data-larg="{900 * v / 3.81:.0f}" data-a="{.35 + i * .35:.2f}" data-d=".8"></i></div></div>""" for i, (n, v) in enumerate(TETOS_2026))
    return dict(pasta=P27, semente=20270327, tom=-3, bpm=106,
        capa=dict(fundo="papel", eb="Farmácia", titulo="Remédio tem dia certo para subir.", tam=124, extra=f"""
  <div class="x" style="top:980px;display:flex;gap:26px;align-items:stretch">
    <div style="width:330px;border-radius:36px;background:{INK};color:#fff;padding:34px 36px"><div style="font-size:34px;font-weight:700;letter-spacing:.12em;color:{MENTA}">MARÇO</div><div class="bn" style="font-size:230px;margin-top:8px">31</div></div>
    <div style="flex:1;border-radius:36px;background:#fff;border:2px solid {FIO};padding:34px 36px"><div class="rt">Teto do reajuste em 2026</div><div class="bn" style="font-size:120px;color:{BRAND_DARK};margin-top:14px">até 3,81%</div>
      <div class="pq" style="margin-top:16px">É teto: a farmácia pode cobrar menos.</div></div></div>"""),
        gancho=dict(eb="Farmácia", frase="Remédio tem <b>dia certo</b> para subir.", extra=f"""
  <div class="x" style="top:840px;display:flex;gap:26px;align-items:stretch" data-a=".2">
    <div style="width:330px;border-radius:36px;background:#192019;border:2px solid #262E27;padding:34px 36px"><div style="font-size:34px;font-weight:700;letter-spacing:.12em;color:{MENTA}">MARÇO</div><div class="bn" style="font-size:230px;margin-top:8px;color:#fff">31</div></div>
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center"><div class="rt">Todo ano, vale um novo teto de preço.</div>
      <div class="bn" style="font-size:96px;color:{MENTA};margin-top:20px" data-a="1.0">até 3,81%</div><div class="pq" style="margin-top:10px" data-a="1.0">foi o teto de 2026</div></div></div>"""),
        cenas=[
            dict(tipo="quadro", dur=3.8, tit="O governo define o <b>teto do reajuste</b>, em três níveis.", html=barras + f"""
  <div class="x card" style="top:1230px;padding:30px 38px" data-a="1.5"><div style="font-size:40px;font-weight:600;letter-spacing:-.025em;line-height:1.25">É teto, não aumento automático: a farmácia pode cobrar menos.</div></div>
  <div class="x pq" style="top:1500px;font-size:28px" data-a="1.5"><b style="color:{INK}">Fonte:</b> CMED, resolução de março de 2026. O teto de 2027 sai no fim de março.</div>"""),
            dict(tipo="tela", dur=4.4, img=[i0, i1], topo=236, troca=[[1.0, 1]], tit="Quanto você gasta? Busque <b>farmácia</b> em Transações.",
                 toques=[(206, 423, .55)], aneis=[([30, c["busca"][1] - 5, 330, 48], 1.2, 0)]),
            dict(tipo="tela", dur=3.4, img=i1, topo=300, tit=f"No exemplo, <b>R$ {SOMA}</b> em {N} compras, só em 2027.",
                 aneis=[([26, c["soma"][1] - 20, 204, 57], .6, 0)]),
        ],
        fim=("Transações no timtimcash", "A busca soma o que encontra. No plano Grátis."))
R27 = {}


REELS = {"03": r03, "07": r07, "12": r12, "15": r15, "19": r19, "22": r22, "27": r27}
if __name__ == "__main__":
    so = sys.argv[1:] or list(REELS)
    for k in so:
        reel(REELS[k]())
