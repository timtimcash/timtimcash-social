# -*- coding: utf-8 -*-
"""Ideia 1 · "Meio a meio ou pela renda?" (para mandar a quem divide a casa). 1080 × 1920, 30 fps, 12,6 s. Trial Reel:
  A (pergunta): "Meio a meio é justo?"
  B (afirmação com número): "Um paga 50% do salário. O outro, 25%."
Exemplo ilustrativo: rendas de R$ 6.000 e R$ 3.000, casa de R$ 3.000 por mês. Meio a meio: R$ 1.500 cada (25% e 50% da
renda). Pela renda: R$ 2.000 e R$ 1.000 (33% de cada renda). Fecha com a Visão geral (plano Grátis).
python3 r_casal.py A|B
"""
import sys
from lote_comum import K, A, MENOS, gancho, pagina, capa, rodar

VAR = (sys.argv[1] if len(sys.argv) > 1 else "A").upper()
R1, R2, CASA = 6000, 3000, 3000
MEIO = CASA / 2
P1, P2 = CASA * R1 / (R1 + R2), CASA * R2 / (R1 + R2)
assert (MEIO, P1, P2) == (1500, 2000, 1000)
assert (MEIO / R1, MEIO / R2) == (.25, .5) and round(P1 / R1, 4) == round(P2 / R2, 4) == .3333

DUR, G, S2, S3, TK, FIM = 12.6, 1.6, 3.6, 6.3, 9.0, 10.7
NB = " "
GANCHOS = {"A": ("Dinheiro a dois", "Meio a meio <b>é justo?</b>"),
           "B": ("Dinheiro a dois", "Um paga 50% do salário. <b>O\u00a0outro, 25%.</b>")}

CSS = f"""
#corpo{{visibility:hidden}}
.cd{{position:absolute;left:90px;width:900px;height:170px;border-radius:36px;background:#fff;border:3px solid {A.FIO};display:flex;
  align-items:center;justify-content:space-between;padding:0 50px;opacity:0}}
.cd .k{{font-size:42px;font-weight:600;color:{A.MUTED}}} .cd .v{{font-size:72px;font-weight:700;letter-spacing:-.045em;color:{A.INK}}}
.cd.casa{{background:{A.INK};border-color:{A.INK}}} .cd.casa .k{{color:{K.DARK_TEXTO}}} .cd.casa .v{{color:#fff}}
#c1{{top:660px}} #c2{{top:860px}} #c3{{top:1110px}}
.ps{{position:absolute;left:90px;width:900px;opacity:0}}
.ps .k{{display:flex;justify-content:space-between;align-items:baseline}}
.ps .q{{font-size:44px;font-weight:700;letter-spacing:-.03em;color:{A.INK}}}
.ps .p{{font-size:64px;font-weight:700;letter-spacing:-.045em}}
.ps .tr{{margin-top:18px;height:56px;border-radius:999px;background:{A.FIO};overflow:hidden}}
.ps .en{{height:56px;border-radius:999px;width:0}}
.ps .s{{margin-top:14px;font-size:34px;font-weight:600;color:{A.MUTED}}}
.pc .p{{color:{K.CORAL_FORTE}}} .pc .en{{background:{A.CORAL}}}
.pv .p{{color:{A.BRAND_DARK}}} .pv .en{{background:{A.BRAND}}}
#m1,#r1{{top:680px}} #m2,#r2{{top:960px}}
.vs{{position:absolute;left:90px;top:1260px;width:880px;font-size:40px;line-height:1.3;font-weight:600;color:{A.INK};opacity:0;text-wrap:balance}}
"""

def pessoa(ident, cls, quem, valor, pct, sobra):
    return f"""<div class="ps {cls}" id="{ident}"><div class="k"><span class="q">{quem}: R${NB}{valor}</span><span class="p num">{pct}%</span></div>
  <div class="tr"><div class="en" id="{ident}e"></div></div><div class="s">do salário · sobram R${NB}{sobra}</div></div>"""

def corpo():
    eb, txt = GANCHOS[VAR]
    return f"""
{gancho(eb, txt)}
<div class="cena papel" id="corpo">
  <div class="eb" id="eb1">No exemplo</div><div class="tt" id="tt1">Rendas diferentes, <b>uma casa</b>.</div>
  <div class="cd" id="c1"><span class="k">Você ganha</span><span class="v num">R${NB}6.000</span></div>
  <div class="cd" id="c2"><span class="k">Seu par ganha</span><span class="v num">R${NB}3.000</span></div>
  <div class="cd casa" id="c3"><span class="k">A casa custa</span><span class="v num">R${NB}3.000</span></div>

  <div class="eb" id="eb2">Jeito 1</div><div class="tt" id="tt2">Meio a meio: R${NB}1.500 <b>cada</b>.</div>
  {pessoa("m1", "pc", "Você", "1.500", 25, "4.500")}
  {pessoa("m2", "pc", "Seu par", "1.500", 50, "1.500")}
  <div class="vs" id="v1">A conta é igual. O peso, não.</div>

  <div class="eb" id="eb3">Jeito 2</div><div class="tt" id="tt3">Pela renda: R${NB}2.000 e R${NB}1.000.</div>
  {pessoa("r1", "pv", "Você", "2.000", 33, "4.000")}
  {pessoa("r2", "pv", "Seu par", "1.000", 33, "2.000")}
  <div class="vs" id="v2">Cada um põe a mesma parte do que ganha.</div>
  <div class="ex" id="ex">Exemplo ilustrativo.</div>
</div>
<div class="cena suave" id="tk">
  <div class="tk-t" id="tkt">Meio a meio divide a conta. <b>Pela renda, divide o peso.</b></div>
  <div class="tk-n" id="tkn">Nenhum dos dois é o certo. O certo é o que vocês combinarem.</div>
</div>
{K.fim("Quanto custa a casa de vocês?", "Na Visão geral do timtimcash, o mês por categoria. No plano Grátis.")}
"""

JS = f"""
const G={G}, S2={S2}, S3={S3}, TK={TK}, FIM={FIM};
function barra2(id, t, a, pct){{ $(id).style.width = (900 * pct / 100 * pout(t, a, a + .7)) + 'px'; }}
function render(t){{
  gancho(t, G);
  vis('corpo', t, G, TK + .01);
  entra('eb1', t, G, S2 - .25); entra('tt1', t, G + .04, S2 - .25);
  entra('c1', t, G + .3, S2 - .25, 50); entra('c2', t, G + .55, S2 - .25, 50); entra('c3', t, G + .85, S2 - .25, 50);
  entra('eb2', t, S2, S3 - .25); entra('tt2', t, S2 + .04, S3 - .25);
  entra('m1', t, S2 + .3, S3 - .25, 20); entra('m2', t, S2 + .55, S3 - .25, 20);
  barra2('m1e', t, S2 + .45, 25); barra2('m2e', t, S2 + .7, 50); entra('v1', t, S2 + 1.5, S3 - .25, 14);
  entra('eb3', t, S3, TK); entra('tt3', t, S3 + .04, TK);
  entra('r1', t, S3 + .3, TK, 20); entra('r2', t, S3 + .55, TK, 20);
  barra2('r1e', t, S3 + .45, 33.3); barra2('r2e', t, S3 + .7, 33.3); entra('v2', t, S3 + 1.5, TK, 14);
  entra('ex', t, G + .3, TK, 10);
  vis('tk', t, TK, FIM + .5); entra('tkt', t, TK, null, 26); entra('tkn', t, TK + .45, null, 14);
  sobe('fim', t, FIM);
}}
"""

def capa_grade():
    def faixa(rot, a, b, cor_a, cor_b, ta, tb):
        return f"""<div style="margin-top:34px"><div style="font-size:34px;font-weight:700;color:{A.BRAND_DEEP};letter-spacing:-.01em">{rot}</div>
  <div style="margin-top:14px;display:flex;height:120px;border-radius:30px;overflow:hidden">
    <div style="width:{a}%;background:{cor_a};display:flex;align-items:center;padding-left:30px;font-size:40px;font-weight:700;color:#fff">{ta}</div>
    <div style="width:{b}%;background:{cor_b};display:flex;align-items:center;padding-left:30px;font-size:40px;font-weight:700;color:#fff">{tb}</div></div></div>"""
    c = f"""{K.logo('suave')}
  <div style="position:absolute;left:90px;top:420px;width:900px">
    <div class="eyebrow">Dinheiro a dois</div>
    <div class="h1" style="font-size:124px;margin-top:30px">Meio a meio ou pela renda?</div>
  </div>
  <div style="position:absolute;left:90px;top:930px;width:900px">
    {faixa("Meio a meio", 50, 50, A.CORAL, K.CORAL_FORTE, "R$" + NB + "1.500", "R$" + NB + "1.500")}
    {faixa("Pela renda", 66.7, 33.3, A.BRAND, A.BRAND_DEEP, "R$" + NB + "2.000", "R$" + NB + "1.000")}
  </div>"""
    return capa(c, "suave")

if __name__ == "__main__":
    notas = [(G + .3, 72), (G + .55, 76), (G + .85, 79), (S2 + .45, 69), (S2 + .7, 69), (S3 + .45, 84), (S3 + .7, 84)]
    rodar("2026-12-15_trial-meio-a-meio-ou-pela-renda", VAR, pagina(corpo(), CSS, JS), DUR, capa_grade(),
          G, [S2, S3, TK, FIM], FIM, notas, 20261220 + (VAR == "B"))
