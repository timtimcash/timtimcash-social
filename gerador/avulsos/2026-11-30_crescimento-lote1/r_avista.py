# -*- coding: utf-8 -*-
"""Ideia 3 · "10% à vista ou 10x sem juros?" (para mandar e salvar), o tema do Reel de 06/11 (o 3º maior alcance do perfil,
mas 87% saíram nos 3 primeiros segundos) com outra abertura e metade do tempo. 1080 × 1920, 30 fps, 12,4 s. Trial Reel:
  A (pergunta): "10% à vista ou 10x sem juros?"
  B (afirmação): "O sem juros tem juros."
Conta (a mesma do Reel aprovado de 06/11): R$ 1.000 por R$ 900 à vista ou 10 x R$ 100, a 1ª parcela em 30 dias.
python3 r_avista.py A|B
"""
import sys
from lote_comum import K, A, MENOS, gancho, pagina, capa, rodar

VAR = (sys.argv[1] if len(sys.argv) > 1 else "A").upper()

def vp(i, n=10, parc=100.0):
    return sum(parc / (1 + i) ** k for k in range(1, n + 1))
lo, hi = 0.0, 0.1
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if vp(mid) > 900 else (lo, mid)
JURO_MES = lo
JURO_ANO = (1 + JURO_MES) ** 12 - 1
DESC_EMPATE = 1 - vp(0.01) / 1000
assert round(JURO_MES * 100, 2) == 1.96 and round(JURO_ANO * 100, 1) == 26.3 and round(DESC_EMPATE * 100, 1) == 5.3

DUR, G, S2, S3, TK, FIM = 12.4, 1.6, 3.7, 6.5, 8.9, 10.5
NB = " "
GANCHOS = {"A": ("Compras de Natal", "10% à vista ou <b>10x sem juros?</b>"),
           "B": ("Compras de Natal", "O sem juros <b>tem juros.</b>")}

CSS = f"""
#corpo{{visibility:hidden}}
.etq{{position:absolute;left:90px;width:900px;height:200px;border-radius:40px;display:flex;align-items:center;justify-content:space-between;
  padding:0 54px;opacity:0}}
.etq .k{{font-size:40px;font-weight:600;letter-spacing:-.015em}} .etq .v{{font-size:84px;font-weight:700;letter-spacing:-.045em}}
#e1{{top:680px;background:{A.SOFT};color:{A.BRAND_DEEP}}} #e2{{top:910px;background:#FBF1DC;color:{A.AMBER_TEXT}}}
#ou{{position:absolute;left:0;width:1080px;top:1150px;text-align:center;font-size:44px;font-weight:700;color:{A.MUTED};opacity:0}}
.br{{position:absolute;left:90px;width:900px;opacity:0}}
.br .k{{font-size:34px;font-weight:600;color:{A.MUTED};display:flex;justify-content:space-between}}
.br .k b{{color:{A.INK};font-weight:700}}
.br .tr{{margin-top:16px;height:44px;border-radius:999px;background:{A.FIO};overflow:hidden}}
.br .en{{height:44px;border-radius:999px;width:0}}
#b1{{top:640px}} #b1 .en{{background:{A.BRAND}}} #b2{{top:800px}} #b2 .en{{background:{A.AMBER}}}
#jl{{position:absolute;left:90px;top:1000px;opacity:0}}
#juro{{position:absolute;left:84px;top:1052px;font-size:210px;line-height:1;font-weight:700;letter-spacing:-.05em;color:{K.CORAL_FORTE};opacity:0}}
#juro small{{font-size:64px;letter-spacing:-.03em;color:{A.INK};margin-left:14px}}
#ano{{position:absolute;left:90px;top:1290px;font-size:40px;font-weight:600;color:{A.MUTED};opacity:0}}
#regua{{position:absolute;left:90px;top:700px;width:900px;height:300px;opacity:0}}
#selo{{position:absolute;left:90px;top:1110px;display:inline-flex;align-items:center;height:170px;padding:0 64px;border-radius:999px;
  background:{A.BRAND};color:#fff;font-size:96px;font-weight:700;letter-spacing:-.045em;opacity:0;transform-origin:0 50%}}
#n3{{position:absolute;left:90px;top:1340px;width:880px;font-size:38px;line-height:1.3;font-weight:500;color:{A.MUTED};opacity:0;text-wrap:balance}}
"""

def regua():
    """Régua de 0% a 2,5% ao mês: o pino do rendimento (1%) e o do juro do parcelado (1,96%)."""
    x = lambda v: 40 + v / 2.5 * 820
    ticks = "".join(f'<line x1="{x(v):.1f}" y1="150" x2="{x(v):.1f}" y2="176" stroke="{A.NEUTRO}" stroke-width="4"/>'
                    f'<text x="{x(v):.1f}" y="222" text-anchor="middle" font-family="Inter" font-weight="600" font-size="30" fill="{A.MUTED}">{str(v).replace(".", ",")}%</text>'
                    for v in (0, 0.5, 1, 1.5, 2, 2.5))
    return f"""<svg id="regua" viewBox="0 0 900 300">
  <rect x="40" y="132" width="820" height="18" rx="9" fill="{A.FIO}"/>
  <rect id="faixa" x="{x(1):.1f}" y="132" width="0" height="18" fill="{A.AMBER}"/>
  {ticks}
  <g id="p1"><circle cx="{x(1):.1f}" cy="141" r="26" fill="{A.BRAND}"/><text x="{x(1):.1f}" y="92" text-anchor="middle" font-family="Inter" font-weight="700" font-size="34" fill="{A.BRAND_DARK}">seu rendimento: 1%</text></g>
  <g id="p2"><circle cx="{x(1.96):.1f}" cy="141" r="26" fill="{K.CORAL_FORTE}"/><text x="{x(1.96):.1f}" y="44" text-anchor="middle" font-family="Inter" font-weight="700" font-size="34" fill="{K.CORAL_FORTE}">parcelado: 1,96%</text></g>
</svg>"""

def fim_calc():
    """Fechamento verde que leva às Calculadoras públicas do site (aba Financiamento, que devolve o mesmo 1,96% ao mês
    para 10 prestações de R$ 100 e R$ 900 financiados; conferido em timtimcash.com/calculadoras em 30/11/2026)."""
    return f"""<div class="cena verde" id="fim" style="transform:translateY(1920px)">
  <div style="position:absolute;left:0;top:470px;width:1080px;display:flex;flex-direction:column;align-items:center;text-align:center">
    {A.logo_vertical("white", 300)}
    <div style="font-size:66px;font-weight:700;letter-spacing:-.045em;line-height:1.06;margin-top:90px;width:860px;text-wrap:balance">Faça a conta do seu parcelado.</div>
    <div style="font-size:40px;font-weight:500;letter-spacing:-.02em;line-height:1.3;margin-top:30px;width:820px;text-wrap:balance">Calculadoras do timtimcash, aba Financiamento. Grátis e sem cadastro.</div>
    <div style="margin-top:70px"><span class="pill">timtimcash.com/calculadoras</span></div>
  </div>
</div>"""

def corpo():
    eb, txt = GANCHOS[VAR]
    return f"""
{gancho(eb, txt)}
<div class="cena papel" id="corpo">
  <div class="eb" id="eb1">No exemplo</div><div class="tt" id="tt1">Um presente de R${NB}1.000.</div>
  <div class="etq" id="e1"><span class="k">À vista, com 10%</span><span class="v num">R${NB}900</span></div>
  <div class="etq" id="e2"><span class="k">10x sem juros</span><span class="v num">10x R${NB}100</span></div>
  <div id="ou">Qual sai mais barato?</div>

  <div class="eb" id="eb2">A conta</div><div class="tt" id="tt2">Parcelar é pegar R${NB}900 <b>emprestado</b>.</div>
  <div class="br" id="b1"><div class="k"><span>Você fica com hoje</span><b class="num">R${NB}900</b></div><div class="tr"><div class="en" id="en1"></div></div></div>
  <div class="br" id="b2"><div class="k"><span>E devolve em 10 meses</span><b class="num">R${NB}1.000</b></div><div class="tr"><div class="en" id="en2"></div></div></div>
  <div class="rot" id="jl">O juro escondido no sem juros</div>
  <div class="num" id="juro"><span id="jv">0,00%</span><small>ao mês</small></div>
  <div id="ano" class="num">26,3% ao ano</div>

  <div class="eb" id="eb3">Quem ganha</div><div class="tt" id="tt3">Seu dinheiro rende menos que <b>1,96% ao mês</b>?</div>
  {regua()}
  <div id="selo">À vista ganha.</div>
  <div id="n3">Rendendo 1% ao mês, um desconto acima de 5,3% já vence o parcelado.</div>
  <div class="ex" id="ex">Exemplo ilustrativo, com a 1ª parcela em 30 dias.</div>
</div>
<div class="cena suave" id="tk">
  <div class="tk-t" id="tkt">Desconto à vista? <b>Faça a conta</b> antes de parcelar.</div>
  <div class="tk-n" id="tkn">Exemplo: R${NB}1.000, R${NB}900 à vista ou 10 parcelas de R${NB}100, a 1ª em 30 dias.</div>
</div>
{fim_calc()}
"""

JS = f"""
const G={G}, S2={S2}, S3={S3}, TK={TK}, FIM={FIM};
function render(t){{
  gancho(t, G);
  vis('corpo', t, G, TK + .01);
  entra('eb1', t, G, S2 - .25); entra('tt1', t, G + .04, S2 - .25);
  entra('e1', t, G + .3, S2 - .25, 60); entra('e2', t, G + .6, S2 - .25, 60); entra('ou', t, G + 1.05, S2 - .25, 16);
  entra('eb2', t, S2, S3 - .25); entra('tt2', t, S2 + .04, S3 - .25);
  entra('b1', t, S2 + .25, S3 - .25, 16); entra('b2', t, S2 + .45, S3 - .25, 16);
  $('en1').style.width = (810 * pout(t, S2 + .35, S2 + .95)) + 'px'; $('en2').style.width = (900 * pout(t, S2 + .55, S2 + 1.2)) + 'px';
  entra('jl', t, S2 + 1.15, S3 - .25, 12); entra('juro', t, S2 + 1.2, S3 - .25, 20);
  $('jv').textContent = fmt(1.96 * pout(t, S2 + 1.25, S2 + 2.05), 2) + '%';
  entra('ano', t, S2 + 1.9, S3 - .25, 12);
  entra('eb3', t, S3, TK); entra('tt3', t, S3 + .04, TK);
  entra('regua', t, S3 + .3, TK, 20);
  $('faixa').setAttribute('width', (0.96 / 2.5 * 820 * pout(t, S3 + .65, S3 + 1.15)).toFixed(1));
  pop('selo', t, S3 + 1.2); entra('n3', t, S3 + 1.5, TK, 12);
  entra('ex', t, G + .3, TK, 10);
  vis('tk', t, TK, FIM + .5); entra('tkt', t, TK, null, 26); entra('tkn', t, TK + .45, null, 14);
  sobe('fim', t, FIM);
}}
"""

def capa_grade():
    c = f"""{K.logo('tinta')}
  <div style="position:absolute;left:90px;top:420px;width:900px">
    <div class="eyebrow">Compras de Natal</div>
    <div class="h1" style="font-size:124px;margin-top:30px;color:#fff">10% à vista ou 10x sem juros?</div>
  </div>
  <div style="position:absolute;left:90px;top:1000px;width:900px;display:flex;gap:22px">
    <div style="flex:1;height:230px;border-radius:36px;background:{A.SOFT};color:{A.BRAND_DEEP};display:flex;flex-direction:column;justify-content:center;padding:0 40px;gap:10px">
      <span style="font-size:32px;font-weight:600">À vista</span><span style="font-size:76px;font-weight:700;letter-spacing:-.045em">R${NB}900</span></div>
    <div style="flex:1;height:230px;border-radius:36px;background:#FBF1DC;color:{A.AMBER_TEXT};display:flex;flex-direction:column;justify-content:center;padding:0 40px;gap:10px">
      <span style="font-size:32px;font-weight:600">10x sem juros</span><span style="font-size:76px;font-weight:700;letter-spacing:-.045em">R${NB}100</span></div>
  </div>
  <div style="position:absolute;left:90px;top:1300px;width:900px;font-size:40px;font-weight:600;color:{K.DARK_TEXTO}">O sem juros do exemplo embute <span style="color:{A.MENTA}">1,96% ao mês</span>.</div>"""
    return capa(c, "tinta")

if __name__ == "__main__":
    notas = [(G + .3, 72), (G + .6, 76), (S2 + .35, 79), (S2 + 1.25, 84), (S3 + 1.2, 88)]
    rodar("2026-12-08_trial-a-vista-ou-10x", VAR, pagina(corpo(), CSS, JS), DUR, capa_grade(),
          G, [S2, S3, TK, FIM], FIM, notas, 20261214 + (VAR == "B"))
