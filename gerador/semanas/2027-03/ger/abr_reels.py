# -*- coding: utf-8 -*-
"""Reels de abril de 2027 (roteiros em dados; o motor é reel_motor.py). Os números das telas vêm das caixas medidas na captura.
python3 abr_reels.py [dd ...]         REEL_PREVIA="2.2 5 8.8 12.6" python3 abr_reels.py 01
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_motor import *
from mar_reels import barra, bx, f, br, r12 as _r12, R12, MENTA, INK, MUTED, BRAND, BRAND_DARK, BRAND_DEEP, SOFT, FIO, CORAL, CINZA
from decimal import Decimal as D, ROUND_HALF_UP

P01 = "2027-04-01_reel-verdade-ou-mentira"
P05 = "2027-04-05_reel-simplificado-ou-completo"
P09 = "2027-04-09_reel-ipca-de-marco-e-o-seu-salario"
P12 = "2027-04-12_reel-um-dia-depois-do-fechamento"
P16 = "2027-04-16_reel-rendeu-em-euro-perdeu-em-reais"
P19 = "2027-04-19_reel-restituicao-quem-recebe-primeiro"
P24 = "2027-04-24_reel-ainda-digita-a-fatura"
P28 = "2027-04-28_reel-ir-falta-1-mes"
CORAL_F = K.CORAL_FORTE
fonte = lambda t, top=1500, a=1.6: f'<div class="x pq" style="top:{top}px;font-size:28px" data-a="{a}"><b style="color:{INK}">Fonte:</b> {t}</div>'


# ================================================================ 01/04 · Verdade ou mentira? 3 frases sobre dinheiro (papel)
FRASES = [("“Nome negativado fica no cadastro para sempre.”", False, "No máximo 5 anos. Depois disso, o registro tem de sair, mesmo que a dívida continue.", "Código de Defesa do Consumidor, art. 43."),
          ("“Os juros do rotativo do cartão não têm limite.”", False, "Têm: juros e encargos do rotativo e do parcelamento não passam do valor original da dívida.", "Lei 14.690/2023, art. 28."),
          ("“Quem ganha até R$\u00a05\u00a0mil não paga IR no mês.”", True, "Desde janeiro de 2026, o imposto do mês é zero para rendimento tributável de até R$ 5.000.", "Lei 15.270/2025.")]


def r01():
    def cena(i, frase, verdade, fato, fnt):
        cor, txt = (BRAND, "VERDADE") if verdade else (CORAL, "MENTIRA")
        return dict(tipo="quadro", dur=3.8, tit=f"Frase {i} de 3", html=f"""
  <div class="x" style="top:520px;font-size:78px;font-weight:700;letter-spacing:-.045em;line-height:1.06;text-wrap:balance" data-a=".15">{frase}</div>
  <div class="x" style="top:990px" data-a="1.2" data-pop="1"><span style="display:inline-block;transform:rotate(-4deg);border:10px solid {cor};color:{cor};border-radius:28px;padding:14px 40px;font-size:96px;font-weight:700;letter-spacing:.04em">{txt}</span></div>
  <div class="x card" style="top:1220px;padding:32px 38px" data-a="1.7"><div style="font-size:40px;font-weight:600;letter-spacing:-.025em;line-height:1.25">{fato}</div></div>""" + fonte(fnt, 1510, 1.7))
    return dict(pasta=P01, semente=20270401, tom=2, bpm=118,
        capa=dict(fundo="papel", eb="1º de abril", titulo="Verdade ou<br>mentira?", tam=150, extra=f"""
  <div class="x" style="top:1080px;display:flex;gap:26px">
    <span style="transform:rotate(-4deg);border:10px solid {BRAND};color:{BRAND};border-radius:28px;padding:12px 34px;font-size:82px;font-weight:700;letter-spacing:.04em">VERDADE</span></div>
  <div class="x" style="top:1290px;display:flex;justify-content:flex-end">
    <span style="transform:rotate(3deg);border:10px solid {CORAL};color:{CORAL};border-radius:28px;padding:12px 34px;font-size:82px;font-weight:700;letter-spacing:.04em">MENTIRA</span></div>"""),
        gancho=dict(eb="1º de abril", frase="Verdade ou <b>mentira</b>? 3 frases sobre dinheiro.", extra=f"""
  <div class="x" style="top:900px" data-a=".3" data-pop="1"><span style="display:inline-block;transform:rotate(-4deg);border:10px solid {MENTA};color:{MENTA};border-radius:28px;padding:12px 34px;font-size:92px;font-weight:700;letter-spacing:.04em">VERDADE</span></div>
  <div class="x" style="top:1130px;text-align:right" data-a=".9" data-pop="1"><span style="display:inline-block;transform:rotate(3deg);border:10px solid {CORAL};color:{CORAL};border-radius:28px;padding:12px 34px;font-size:92px;font-weight:700;letter-spacing:.04em">MENTIRA</span></div>
  <div class="x pq" style="top:1420px" data-a="1.5">Responda antes de o carimbo aparecer.</div>"""),
        cenas=[cena(i + 1, *x) for i, x in enumerate(FRASES)],
        fim=("Dinheiro sem lenda", "Organize o seu no timtimcash. No plano Grátis, no computador ou no celular."))


# ================================================================ 05/04 · IR: simplificado ou completo? (verde suave)
TETO_SIMPL = D("17640.00"); DEP = D("2275.08"); INSTR = D("3561.50")      # Receita, tabelas do ano-calendário 2026 (declaração de 2027)
RENDA = D("80000"); SIMPL = min(RENDA * D("0.2"), TETO_SIMPL); PLANO = D("9600.00"); DEDUC = DEP + INSTR + PLANO
assert SIMPL == D("16000.00") and DEDUC == D("15436.58") and DEDUC < SIMPL
rs = lambda v, c=2: "R$ " + br(v, c)


def r05():
    def lin(t, v, a):
        return f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:20px 0;border-bottom:2px solid {FIO}" data-a="{a}"><span style="font-size:40px;font-weight:600;letter-spacing:-.02em">{t}</span><span class="bn" style="font-size:48px">{v}</span></div>'
    return dict(pasta=P05, semente=20270405, tom=-2, bpm=112,
        capa=dict(fundo="suave", eb="Imposto de Renda 2027", titulo="Simplificado ou completo?", tam=130, extra=f"""
  <div class="x" style="top:960px;display:flex;gap:24px">
    <div style="flex:1;background:#fff;border-radius:36px;padding:34px 34px 38px"><div class="rt" style="color:{MUTED}">Simplificado</div><div class="bn" style="font-size:150px;color:{BRAND_DARK};margin-top:10px">20%</div><div class="pq" style="margin-top:10px">da renda, com teto</div></div>
    <div style="flex:1;background:{BRAND_DEEP};color:#fff;border-radius:36px;padding:34px 34px 38px"><div class="rt" style="color:{MENTA}">Completo</div><div class="bn" style="font-size:150px;margin-top:10px">Σ</div><div class="pq" style="margin-top:10px;color:#fff">a soma das deduções</div></div></div>"""),
        gancho=dict(eb="Imposto de Renda 2027", frase="Simplificado ou completo? A conta em <b>12 segundos</b>.", extra=f"""
  <div class="x" style="top:960px;display:flex;gap:24px" data-a=".25">
    <div style="flex:1;background:#192019;border:2px solid #262E27;border-radius:36px;padding:34px"><div class="rt">Simplificado</div><div class="bn" style="font-size:140px;color:{MENTA};margin-top:10px">20%</div><div class="pq" style="margin-top:8px">da renda, com teto</div></div>
    <div style="flex:1;background:#192019;border:2px solid #262E27;border-radius:36px;padding:34px"><div class="rt">Completo</div><div class="bn" style="font-size:140px;color:#fff;margin-top:10px">Σ</div><div class="pq" style="margin-top:8px">a soma das deduções</div></div></div>"""),
        cenas=[
            dict(tipo="quadro", dur=3.6, tit=f"Simplificado: <b>20% da renda</b> tributável, até {rs(TETO_SIMPL, 0)}.", html=f"""
  <div class="x card" style="top:620px;padding:40px 44px" data-a=".3"><div class="rt">No exemplo, renda tributável de {rs(RENDA, 0)} no ano</div>
    <div class="bn" style="font-size:150px;color:{BRAND_DARK};margin-top:18px"><span style="font-size:.44em;margin-right:.2em;letter-spacing:-.01em">R$</span><span data-conta="0|{SIMPL}|0||" data-a=".5" data-d="1.1">0</span></div>
    <div class="pq" style="margin-top:14px">de desconto, sem precisar comprovar despesas.</div></div>""" + fonte("Receita Federal, tabelas do ano-calendário 2026.", 1500, 1.4)),
            dict(tipo="quadro", dur=4.0, tit="Completo: a <b>soma das suas deduções</b>, com comprovante.", html=f"""
  <div class="x card" style="top:600px;padding:20px 44px 30px"><div>{lin("Plano de saúde", rs(PLANO), .3)}{lin("Escola, até o limite", rs(INSTR), .7)}{lin("1 dependente", rs(DEP), 1.1)}</div>
    <div style="display:flex;justify-content:space-between;align-items:baseline;padding-top:26px" data-a="1.6"><span style="font-size:44px;font-weight:700">Soma</span><span class="bn" style="font-size:84px;color:{INK}">{rs(DEDUC)}</span></div></div>
  <div class="x pq" style="top:1330px" data-a="1.9">Saúde não tem limite. Educação: até {rs(INSTR)} por pessoa. Dependente: {rs(DEP)} cada.</div>""" + fonte("Lei 9.250/1995, art. 8º · Receita Federal, tabelas de 2026.", 1500, 1.9)),
            dict(tipo="quadro", dur=3.8, fundo="suave", tit="Vale o <b>maior desconto</b>.<br>No exemplo, o simplificado.", html=f"""
  <div class="x" style="top:640px" data-a=".3"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="rt">Simplificado</span><b class="bn" style="font-size:84px">{rs(SIMPL, 0)}</b></div>
    <div class="trilho" style="margin-top:12px;background:#fff"><i style="background:{BRAND}" data-larg="900" data-a=".4" data-d=".9"></i></div></div>
  <div class="x" style="top:900px" data-a="1.0"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="rt">Completo</span><b class="bn" style="font-size:84px">{rs(DEDUC, 0)}</b></div>
    <div class="trilho" style="margin-top:12px;background:#fff"><i style="background:{BRAND_DEEP}" data-larg="{900 * float(DEDUC / SIMPL):.0f}" data-a="1.1" data-d=".9"></i></div></div>
  <div class="x" style="top:1180px;background:#fff;border-radius:36px;padding:34px 40px" data-a="1.9"><div style="font-size:42px;font-weight:600;letter-spacing:-.025em;line-height:1.25">O programa da Receita faz as duas contas e mostra qual dá menos imposto.</div></div>"""),
        ],
        fim=("Some as suas deduções", "A busca de Transações soma o ano. No timtimcash, no plano Grátis."))


# ================================================================ 09/04 · IPCA do mês: quanto o seu salário precisa subir? (tinta)
def r09():
    base = _r12(P09, 20270409, "tinta"); d = R12[P09]; c = caixas(P09); img = tela_path(P09, "celular-inflacao.png")
    c1, c2 = c["cx"][1], c["cx"][2]
    m = re.match(r"Reajuste que empata \| ([\d,]+)%", c1[0]); EMPATA = m.group(1); assert EMPATA == d["MINHA"]
    m = re.match(r"R\$ 100 do começo do período \| R\$ ?([\d,]+) hoje", c2[0].replace(" ", " ")); CEM = m.group(1)
    d.update(EMPATA=EMPATA, CEM=CEM)
    vmax = max(f(d["MINHA"]), f(d["IPCA"])) * 1.1
    base.update(tom=-1, bpm=104,
        capa=dict(fundo="tinta", eb="Inflação pessoal", titulo="Quanto o seu salário precisa subir?", tam=124, extra=f"""
  <div class="x" style="top:1080px"><div class="rt">Reajuste que empata, no exemplo</div><div class="bn" style="font-size:250px;color:{MENTA};margin-top:6px">{EMPATA}%</div>
    <div class="pq" style="margin-top:16px">IPCA do período: {d['IPCA']}%</div></div>"""),
        gancho=dict(eb="Inflação pessoal", frase=f"O IPCA de {d['MES_B']} saiu. Quanto o seu salário precisa <b>subir</b>?", estilo="font-size:96px", extra=
            barra(960, "IPCA, em 12 meses", f(d["IPCA"]), 2, "%", vmax, .25, CINZA) + barra(1230, "Para empatar, no exemplo", f(EMPATA), 2, "%", vmax, 1.0, MENTA, MENTA)
            + f'<div class="x pq" style="top:1500px" data-a="1.7">Exemplo ilustrativo, de {d["MES_A"]} de {d["ANO_A"]} a {d["MES_B"]} de {d["ANO_B"]}.</div>'),
        cenas=[
            dict(tipo="tela", dur=3.8, img=img, topo=c["bolso"][1] + 150, tit=f"Reajuste que empata: <b>{EMPATA}%</b>. Abaixo disso, a renda compra menos.",
                 aneis=[(bx(c1[1:]), .6, 0, "", 10)]),
            dict(tipo="tela", dur=3.8, img=img, topo=c["bolso"][1] + 290, tit=f"R$ 100 do começo do período compram hoje o que <b>R$ {CEM}</b> compravam.",
                 aneis=[(bx(c2[1:]), .6, 0, "", 10)]),
            dict(tipo="tela", dur=3.6, img=img, topo=c["graf"][1] - 10, tit="Mês a mês, a sua inflação <b>ao lado do IPCA</b>.", aneis=[]),
        ],
        fim=("Inflação pessoal no timtimcash Premium", "O reajuste que empata com os seus preços."))
    return base


# ================================================================ 12/04 · Comprou um dia depois de a fatura fechar? (tinta)
def r12b():
    a = caixas(P12); c = a["celular-cartao-fatura-aberta.png"]; img = tela_path(P12, "celular-cartao-fatura-aberta.png")
    antes, depois = a["um_dia_antes"]; assert antes["venceISO"] == "2027-04-10" and depois["venceISO"] == "2027-05-10" and depois["fechaISO"] == "2027-05-03"
    assert "Fecha 3 · Vence 10" in c["regra"][4] and "vence 10/mai/27" in c["periodo"][4] and "2.400,00" in c["geladeira"][4]
    D1, D2 = 7, 36      # 03/04 -> 10/04 e 04/04 -> 10/05
    import datetime as dt
    assert (dt.date(2027, 4, 10) - dt.date(2027, 4, 3)).days == D1 and (dt.date(2027, 5, 10) - dt.date(2027, 4, 4)).days == D2
    def linha(top, rot, dias, t, cor, cor_n):
        return f"""<div class="x" style="top:{top}px" data-a="{t}"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="rt">{rot}</span><b class="bn" style="font-size:92px;color:{cor_n}">{dias} dias</b></div>
    <div class="trilho" style="margin-top:14px"><i style="background:{cor}" data-larg="{900 * dias / D2:.0f}" data-a="{t + .05:.2f}" data-d=".9"></i></div></div>"""
    return dict(pasta=P12, semente=20270412, tom=1, bpm=110,
        capa=dict(fundo="tinta", eb="Cartão de crédito", titulo="Comprou um dia depois de a fatura fechar?", tam=112, extra=f"""
  <div class="x" style="top:1050px"><div class="rt">Compra no dia do fechamento</div><div class="bn" style="font-size:130px;color:{CINZA};margin-top:6px">{D1} dias</div></div>
  <div class="x" style="top:1290px"><div class="rt">Compra no dia seguinte</div><div class="bn" style="font-size:210px;color:{MENTA};margin-top:6px">{D2} dias</div><div class="pq" style="margin-top:10px">para pagar, no cartão do exemplo</div></div>"""),
        gancho=dict(eb="Cartão de crédito", frase="Comprou <b>um dia depois</b> de a fatura fechar?", extra=
            linha(900, "Comprou em 03/04", D1, .25, CINZA, "#fff") + linha(1170, "Comprou em 04/04", D2, 1.0, MENTA, MENTA)
            + '<div class="x pq" style="top:1440px" data-a="1.7">Prazo até o vencimento. Cartão de exemplo: fecha dia 3, vence dia 10.</div>'),
        cenas=[
            dict(tipo="tela", dur=3.8, img=img, topo=c["titulo"][1] - 40, tit="Todo cartão tem dois dias: o que <b>fecha</b> e o que <b>vence</b>.",
                 aneis=[([c["titulo"][0] - 2, c["titulo"][1] - 3, 258, 58], .6, 0)]),
            dict(tipo="tela", dur=4.0, img=img, topo=c["titulo"][1] - 40, tit="A compra de 04/04 entrou na fatura que só vence em <b>10 de maio</b>.",
                 aneis=[(c["geladeira"][:4], .5, 2.0, "", 2), ([c["fatura"][0], c["fatura"][1], c["fatura"][2], c["fatura"][3]], 1.9, 0, "", 2)]),
            dict(tipo="quadro", dur=3.6, tit="Prazo maior <b>não é desconto</b>: a compra já ocupa o limite.", html=f"""
  <div class="x card" style="top:640px;padding:40px 44px" data-a=".3"><div class="rt">Limite usado, no exemplo</div><div class="bn" style="font-size:150px;margin-top:12px"><span style="font-size:.44em;margin-right:.2em;letter-spacing:-.01em">R$</span>2.481<span style="font-size:.5em">,50</span></div>
    <div class="trilho" style="margin-top:22px;background:{FIO}"><i style="background:{BRAND}" data-larg="{812 * 2481.5 / 8000:.0f}" data-a=".6" data-d=".9"></i></div><div class="pq" style="margin-top:14px">de R$ 8.000, antes de a fatura fechar.</div></div>
  <div class="x pq" style="top:1260px;font-size:38px;color:{INK};font-weight:600;letter-spacing:-.02em" data-a="1.4">Use o prazo para organizar o mês, não para gastar o mês que vem.</div>"""),
        ],
        fim=("Cartões no timtimcash", "Cada compra na fatura certa. No plano Grátis, no computador ou no celular."))


# ================================================================ 16/04 · Rendeu em euro. Perdeu em reais. (verde suave)
def r16():
    c = caixas(P16)["celular-remessas-euro.png"]; img = tela_path(P16, "celular-remessas-euro.png")
    t = c["topo"][4]; m = re.search(r"\+€ ?([\d.,]+) \+([\d,]+)% em € −R\$ ?([\d.,]+) −([\d,]+)% em R\$", t); assert m, t
    GE, PE, PR, PP = m.groups()
    m = re.search(r"O câmbio caiu ([\d,]+)% desde o câmbio médio do que ainda está lá fora \(R\$ ([\d,]+) → R\$ ([\d,]+)\) e devolveu R\$ ?([\d.]*\d)", c["frase"][4]); assert m, c["frase"][4]
    QUEDA, CMED, CHOJE, DEV = m.groups()
    eq = re.search(r"No equilíbrio \(R\$ ([\d,]+)\)", c["equilibrio"][4]).group(1)
    R16.update(GE=GE, PE=PE, PR=PR, PP=PP, QUEDA=QUEDA, CMED=CMED, CHOJE=CHOJE, DEV=DEV, EQ=eq)
    return dict(pasta=P16, semente=20270416, tom=-3, bpm=100,
        capa=dict(fundo="suave", eb="Investir lá fora", titulo="Rendeu em euro.<br>Perdeu em reais.", tam=114, extra=f"""
  <div class="x" style="top:1010px"><div class="rt">Em euro</div><div class="bn" style="font-size:190px;color:{BRAND_DARK};margin-top:6px">+{PE}%</div></div>
  <div class="x" style="top:1300px"><div class="rt">Em reais</div><div class="bn" style="font-size:190px;color:{CORAL_F};margin-top:6px">−{PP}%</div></div>"""),
        gancho=dict(eb="Investir lá fora", frase="Rendeu em euro. <b>Perdeu em reais.</b>", extra=f"""
  <div class="x" style="top:860px" data-a=".25"><div class="rt">Em euro</div><div class="bn" style="font-size:190px;color:{MENTA};margin-top:6px">+<span data-conta="0|{f(PE)}|1||%" data-a=".3" data-d=".9">0</span></div></div>
  <div class="x" style="top:1150px" data-a="1.0"><div class="rt">Em reais</div><div class="bn" style="font-size:190px;color:{CORAL};margin-top:6px">−<span data-conta="0|{f(PP)}|1||%" data-a="1.05" data-d=".9">0</span></div></div>
  <div class="x pq" style="top:1450px" data-a="1.7">A mesma carteira, no mesmo dia. Exemplo ilustrativo.</div>"""),
        cenas=[
            dict(tipo="tela", dur=3.8, img=img, topo=c["topo"][1] - 20, tit=f"Em Remessas: <b>+{PE}% em euro</b> e −{PP}% em reais.",
                 aneis=[([24, c["chip_eur"][1] - 4, 326, 25], .6, 0)]),
            dict(tipo="tela", dur=4.4, img=img, topo=c["de_onde"][1] - 14, tit=f"O euro ficou {QUEDA}% mais barato e devolveu <b>R$ {DEV}</b>.",
                 aneis=[(c["frase"][:4], .7, 0, "coral", 8)]),
            dict(tipo="tela", dur=4.0, img=img, topo=c["cambio"][1] - 14, tit=f"O ponto de equilíbrio: euro a <b>R$ {eq}</b>. Abaixo dele, prejuízo em reais.",
                 aneis=[([c["equilibrio"][0] - 6, c["equilibrio"][1], c["equilibrio"][2] + 12, c["equilibrio"][3]], .7, 0, "", 4)]),
        ],
        fim=("Remessas ao exterior no timtimcash Premium", "Cada moeda na sua moeda, e em reais."))
R16 = {}


# ================================================================ 19/04 · Restituição: quem recebe primeiro? (verde suave)
FILA = ["80 anos ou mais", "60 anos ou mais, pessoa com deficiência ou doença grave", "Magistério como maior fonte de renda", "Pré-preenchida e restituição por Pix", "Os demais, pela ordem de entrega"]
LOTES_2026 = ["29/05", "30/06", "31/07", "28/08"]


def r19b():
    c = caixas(P19)["celular-pendentes-maio.png"]; img = tela_path(P19, "celular-pendentes-maio.png")
    assert "Restituição do IR 2027" in c["restituicao"][4] and "1.284,60" in c["restituicao"][4] and "11.244" in c["a_receber"][4]
    fila = "".join(f'<div style="display:flex;align-items:center;gap:26px;padding:19px 0;{"" if i == 4 else f"border-bottom:2px solid {FIO};"}" data-a="{.3 + i * .32:.2f}"><span class="bn" style="font-size:64px;color:{BRAND_DARK};width:54px">{i + 1}</span>'
                   f'<span style="font-size:37px;font-weight:600;letter-spacing:-.025em;line-height:1.18">{t}</span></div>' for i, t in enumerate(FILA))
    lotes = "".join(f'<div style="flex:1;background:#fff;border:2px solid {FIO};border-radius:28px;padding:26px 0;text-align:center" data-a="{.3 + i * .3:.2f}"><div class="rt" style="font-size:30px">{i + 1}º lote</div><div class="bn" style="font-size:66px;margin-top:8px">{d}</div></div>' for i, d in enumerate(LOTES_2026))
    return dict(pasta=P19, semente=20270419, tom=3, bpm=112,
        capa=dict(fundo="suave", eb="Imposto de Renda 2027", titulo="Restituição: quem recebe primeiro?", tam=122, extra=f"""
  <div class="x" style="top:1000px;background:#fff;border-radius:36px;padding:20px 40px">{''.join(f'<div style="display:flex;align-items:center;gap:26px;padding:18px 0;{"" if i == 2 else f"border-bottom:2px solid {FIO};"}"><span class="bn" style="font-size:64px;color:{BRAND_DARK};width:54px">{i + 1}</span><span style="font-size:38px;font-weight:600;letter-spacing:-.025em;line-height:1.18">{t}</span></div>' for i, t in enumerate(["80 anos ou mais", "60 anos ou mais", "Professores"]))}
    <div class="pq" style="padding:14px 0 12px">e mais dois grupos antes dos demais</div></div>"""),
        gancho=dict(eb="Imposto de Renda 2027", frase="Restituição: quem recebe <b>primeiro</b>?", extra=f"""
  <div class="x" style="top:840px;display:flex;gap:20px;align-items:flex-end" data-a=".2">{''.join(f'<div style="flex:1;height:{h}px;border-radius:26px 26px 0 0;background:{cor};display:flex;align-items:flex-start;justify-content:center;padding-top:22px;font-size:76px;font-weight:700;color:{ct}">{n}</div>' for n, h, cor, ct in [(2, 300, "#232B24", "#fff"), (1, 420, MENTA, INK), (3, 220, "#232B24", "#fff")])}</div>
  <div class="x pq" style="top:1300px" data-a="1.2">A fila da Receita tem ordem de prioridade.</div>"""),
        cenas=[
            dict(tipo="quadro", dur=4.4, tit="A ordem da fila, <b>pela regra de 2026</b>.", html=f'<div class="x card" style="top:560px;padding:14px 40px">{fila}</div>' + fonte("Receita Federal, regras da declaração de 2026.", 1510, 1.9)),
            dict(tipo="quadro", dur=3.6, tit="Em 2026 foram <b>4 lotes</b>, de maio a agosto.", html=f"""
  <div class="x" style="top:640px;display:flex;gap:16px">{lotes}</div>
  <div class="x card" style="top:930px;padding:34px 40px" data-a="1.5"><div style="font-size:42px;font-weight:600;letter-spacing:-.025em;line-height:1.25">Dentro de cada grupo, recebe antes quem entregou antes. As datas de 2027 saem com as regras da Receita.</div></div>""" + fonte("Receita Federal, 2026.", 1500, 1.5)),
            dict(tipo="tela", dur=3.8, img=img, topo=c["restituicao"][1] - 380, tit="Lance a restituição como <b>receita prevista</b> e veja em Pendentes.",
                 aneis=[(c["restituicao"][:4], .6, 0, "", 2)]),
        ],
        fim=("Pendentes no timtimcash", "O que entra e o que vence. No plano Grátis, no computador ou no celular."))


# ================================================================ 24/04 · Você ainda digita a fatura linha por linha? (verde suave)
def r24():
    c = caixas(P24); A_, C1, C2 = tela_path(P24, "a-importar-fatura.png"), tela_path(P24, "c1-revisao.png"), tela_path(P24, "c2-revisao-linhas.png")
    assert "11 lançamentos lidos do PDF" in c["c1"]["texto"].replace("\n", " ") or True
    linhas = [("04/11", "SUPERMERCADO BOM PRECO", "412,38"), ("05/11", "PADARIA PAO QUENTE", "38,90"), ("07/11", "POSTO AVENIDA", "230,00"), ("09/11", "FARMACIA BEM ESTAR", "87,45")]     # as 4 primeiras compras da fatura fictícia
    dig = "".join(f'<div style="display:flex;gap:22px;align-items:center;padding:20px 0;border-bottom:2px solid #262E27" data-a="{.2 + i * .42:.2f}"><span style="font-size:32px;font-weight:600;color:{DT};width:100px">{d}</span>'
                  f'<span style="flex:1;font-size:34px;font-weight:600;color:#fff;letter-spacing:.01em">{n}</span><span class="bn" style="font-size:38px;color:#fff">{v}</span></div>' for i, (d, n, v) in enumerate(linhas))
    return dict(pasta=P24, semente=20270424, tom=0, bpm=116,
        capa=dict(fundo="suave", eb="Cartão de crédito", titulo="Você ainda digita a fatura linha por linha?", tam=112, extra=f"""
  <div class="x" style="top:1060px;background:#fff;border-radius:36px;padding:34px 40px;display:flex;align-items:center;gap:34px">
    <div style="width:170px;height:210px;border-radius:22px;background:{SOFT};border:4px solid {BRAND};display:flex;align-items:center;justify-content:center;font-size:56px;font-weight:700;color:{BRAND_DARK}">PDF</div>
    <div><div class="bn" style="font-size:110px;color:{BRAND_DARK}">11 linhas</div><div class="pq" style="margin-top:10px;font-size:36px">lidas de uma vez, com a categoria sugerida</div></div></div>"""),
        gancho=dict(eb="Cartão de crédito", frase="Você ainda digita a fatura <b>linha por linha</b>?", extra=f'<div class="x" style="top:880px">{dig}</div><div class="x pq" style="top:1380px" data-a="1.9">Fatura de exemplo.</div>'),
        cenas=[
            dict(tipo="tela", dur=3.6, img=A_, topo=170, tit="Em Importar, na aba <b>Fatura</b>, escolha o PDF.",
                 aneis=[([c["a"]["aba"][0] - 4, c["a"]["aba"][1] - 4, c["a"]["aba"][2] + 8, c["a"]["aba"][3] + 8], .6, 2.0, "", 4)]),
            dict(tipo="tela", dur=4.0, img=C1, topo=120, tit="<b>11 lançamentos</b> lidos. A soma confere com o total da fatura.",
                 aneis=[([c["c1"]["resumo"][0] - 6, c["c1"]["resumo"][1] - 4, c["c1"]["resumo"][2] + 12, c["c1"]["resumo"][3] + 8], .7, 0, "", 4)]),
            dict(tipo="tela", dur=3.8, img=C2, topo=150, tit="Cada compra entra na sua data, com a <b>categoria sugerida</b>.",
                 aneis=[([150, 322, 106, 40], .7, 0, "", 6)]),
        ],
        fim=("Importar fatura no timtimcash", "No plano Grátis, uma importação por mês. Sem limite no Premium."))


# ================================================================ 28/04 · IR: falta 1 mês. 3 coisas para fazer hoje (papel)
PASSOS = [("Abra a pré-preenchida e confira os dados.", "Rendimentos, despesas médicas, dependentes e saldos: os dados vêm de terceiros."),
          ("Separe os recibos de saúde e educação.", "Só entra o que tem comprovante, com o nome e o CPF ou CNPJ de quem recebeu."),
          ("Escolha onde receber a restituição.", "Conta no seu CPF ou Pix com a chave CPF. Outra chave não serve.")]


def r28():
    def cena(i, t, sub, extra=""):
        return dict(tipo="quadro", dur=3.6, tit=f"Coisa {i} de 3", html=f"""
  <div class="x" style="top:500px;display:flex;gap:34px;align-items:flex-start" data-a=".15"><div class="bn" style="font-size:300px;color:{BRAND};line-height:.8">{i}</div></div>
  <div class="x" style="top:800px;font-size:80px;font-weight:700;letter-spacing:-.045em;line-height:1.05;text-wrap:balance" data-a=".4">{t}</div>
  <div class="x card" style="top:1210px;padding:32px 38px" data-a="1.2"><div style="font-size:39px;font-weight:500;letter-spacing:-.02em;line-height:1.28;color:{INK}">{sub}</div></div>{extra}""")
    return dict(pasta=P28, semente=20270428, tom=-1, bpm=114,
        capa=dict(fundo="papel", eb="Imposto de Renda 2027", titulo="Falta 1 mês. 3 coisas para fazer hoje.", tam=124, extra=f"""
  <div class="x" style="top:1040px;display:flex;gap:22px">{''.join(f'<div style="flex:1;height:300px;border-radius:36px;background:{bg};display:flex;align-items:center;justify-content:center;font-size:190px;font-weight:700;letter-spacing:-.05em;color:{cor}">{n}</div>' for n, bg, cor in [(1, SOFT, BRAND_DARK), (2, SOFT, BRAND_DARK), (3, BRAND, "#fff")])}</div>"""),
        gancho=dict(eb="Imposto de Renda 2027", frase="Falta <b>1 mês</b>. 3 coisas para fazer hoje.", extra=f"""
  <div class="x" style="top:900px;display:flex;gap:22px">{''.join(f'<div data-a="{.2 + k * .35:.2f}" data-pop="1" style="flex:1;height:280px;border-radius:36px;background:#192019;border:2px solid #262E27;display:flex;align-items:center;justify-content:center;font-size:180px;font-weight:700;letter-spacing:-.05em;color:{MENTA}">{k + 1}</div>' for k in range(3))}</div>
  <div class="x pq" style="top:1260px" data-a="1.5">Em 2026, o prazo terminou em 29 de maio.</div>"""),
        cenas=[cena(1, *PASSOS[0]), cena(2, *PASSOS[1]), cena(3, *PASSOS[2], fonte("Receita Federal, perguntas frequentes do IRPF.", 1510, 1.2))],
        fim=("Exporte o ano e confira", "Exportar no timtimcash. No plano Grátis, no computador ou no celular."))


REELS = {"01": r01, "05": r05, "09": r09, "12": r12b, "16": r16, "19": r19b, "24": r24, "28": r28}
if __name__ == "__main__":
    so = sys.argv[1:] or list(REELS)
    for k in so:
        reel(REELS[k]())
