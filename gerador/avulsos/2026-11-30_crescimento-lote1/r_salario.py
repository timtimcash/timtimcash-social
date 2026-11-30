# -*- coding: utf-8 -*-
"""Ideia 2 · "Salário caiu: a conta da semana" (para salvar). 1080 × 1920, 30 fps, 12,3 s. Trial Reel, 2 aberturas:
  A (pergunta): "Salário caiu. O que fazer primeiro?"
  B (afirmação com número): "R$ 3.000 de salário. R$ 225 por semana."
Miolo igual nas duas (exemplo ilustrativo): R$ 3.000 de salário, R$ 1.800 de contas fixas, 10% para a reserva (R$ 300),
sobram R$ 900, divididos por 4 semanas = R$ 225 por semana. Fecha com Pendentes (plano Grátis).
python3 r_salario.py A|B      REEL_PREVIA="0 1 2.5 4.5 7.9 9.5 11.5" python3 r_salario.py A
"""
import sys
from lote_comum import K, A, MENOS, gancho, pagina, capa, rodar

VAR = (sys.argv[1] if len(sys.argv) > 1 else "A").upper()
SAL, FIXAS, PCT_RES = 3000, 1800, 10
RES = SAL * PCT_RES // 100
SOBRA = SAL - FIXAS - RES
SEMANAS = 4
POR_SEMANA = SOBRA / SEMANAS
assert (RES, SOBRA, POR_SEMANA) == (300, 900, 225)

DUR, G, P2, P3, TK, FIM = 12.3, 1.6, 3.75, 5.8, 8.7, 10.35
NB = " "
GANCHOS = {
    "A": ("Dia do salário", f"Salário caiu. <b>O que fazer primeiro?</b>"),
    "B": ("A conta da semana", f"R${NB}3.000 de salário. <b>R${NB}225 por semana.</b>"),
}

CSS = f"""
#corpo{{visibility:hidden}}
.lab{{position:absolute;left:90px;top:690px;opacity:0}}
#saldo{{position:absolute;left:84px;top:742px;font-size:210px;line-height:1;font-weight:700;letter-spacing:-.05em;color:{A.INK};opacity:0}}
.delta{{position:absolute;left:90px;top:985px;font-size:62px;font-weight:700;letter-spacing:-.035em;opacity:0}}
#d1{{color:{K.CORAL_FORTE}}} #d2{{color:{A.BRAND_DARK}}} #dv{{color:{A.INK}}}
.chips{{position:absolute;left:90px;top:1100px;width:900px;display:flex;flex-wrap:wrap;gap:20px}}
.chips .chip{{opacity:0;height:112px;font-size:48px;padding:0 48px}}
.chip.res{{background:{A.SOFT};border-color:{A.SOFT};color:{A.BRAND_DEEP}}}
#sem{{position:absolute;left:90px;top:1100px;width:900px;display:flex;gap:22px}}
.bl{{flex:1;height:300px;border-radius:34px;background:#fff;border:3px solid {A.FIO};display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:16px;opacity:0}}
.bl .s{{font-size:30px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:{A.MUTED}}}
.bl .v{{font-size:52px;font-weight:700;letter-spacing:-.04em;color:{A.BRAND_DEEP}}}
.bl.on{{background:{A.SOFT};border-color:{A.SOFT}}}
#res{{position:absolute;left:90px;top:1440px;font-size:76px;font-weight:700;letter-spacing:-.045em;color:{A.INK};opacity:0}}
#res b{{color:{A.BRAND_DARK}}}
"""

def corpo():
    sem = "".join(f'<div class="bl" id="b{i}"><span class="s">Semana {i + 1}</span><span class="v num">R${NB}225</span></div>' for i in range(SEMANAS))
    eb, txt = GANCHOS[VAR]
    return f"""
{gancho(eb, txt)}
<div class="cena papel" id="corpo">
  <div class="eb" id="eb1">Passo 1 de 3</div><div class="tt" id="tt1">Separe o que já tem <b>dono</b>.</div>
  <div class="eb" id="eb2">Passo 2 de 3</div><div class="tt" id="tt2">Guarde <b>antes</b> de gastar.</div>
  <div class="eb" id="eb3">Passo 3 de 3</div><div class="tt" id="tt3">Divida o resto pelas <b>semanas</b>.</div>
  <div class="lab rot" id="l1">Salário do exemplo</div>
  <div class="lab rot" id="l2">Sobra depois das contas fixas</div>
  <div class="lab rot" id="l3">Sobra depois da reserva</div>
  <div class="num" id="saldo">R${NB}3.000</div>
  <div class="delta num" id="d1">{MENOS}R${NB}1.800 de contas fixas</div>
  <div class="chips" id="ch1"><span class="chip">Aluguel</span><span class="chip">Luz</span><span class="chip">Internet</span><span class="chip">Transporte</span></div>
  <div class="delta num" id="d2">{MENOS}R${NB}300 para a reserva (10%)</div>
  <div class="chips" id="ch2"><span class="chip res">Reserva</span></div>
  <div class="delta num" id="dv">R${NB}900 ÷ 4 semanas</div>
  <div id="sem">{sem}</div>
  <div class="num" id="res"><b>R${NB}225</b> por semana</div>
  <div class="ex" id="ex">Exemplo ilustrativo.</div>
</div>
<div class="cena suave" id="tk">
  <div class="tk-t" id="tkt">Gaste pela <b>semana</b>, não pelo saldo.</div>
  <div class="tk-n" id="tkn">Exemplo: salário de R${NB}3.000, R${NB}1.800 de contas fixas e 10% para a reserva.</div>
</div>
{K.fim("O que já tem dono, em Pendentes.", "No plano Grátis do timtimcash, no computador ou no celular.")}
"""

JS = f"""
const G={G}, P2={P2}, P3={P3}, TK={TK}, FIM={FIM};
function render(t){{
  gancho(t, G);
  vis('corpo', t, G, TK + .01);
  entra('eb1', t, G, P2 - .25); entra('tt1', t, G + .04, P2 - .25);
  entra('eb2', t, P2, P3 - .25); entra('tt2', t, P2 + .04, P3 - .25);
  entra('eb3', t, P3, TK); entra('tt3', t, P3 + .04, TK);
  entra('l1', t, G + .1, G + 1.0, 14); entra('l2', t, G + 1.15, P2 + .5, 14); entra('l3', t, P2 + .65, P3 + .3, 14);
  pop('saldo', t, G + .08);
  let v = 3000; if (t >= G + 1.0) v = 3000 - 1800 * pout(t, G + 1.0, G + 1.7); if (t >= P2 + .5) v = 1200 - 300 * pout(t, P2 + .5, P2 + 1.1);
  $('saldo').textContent = 'R$\\u00a0' + fmt(v, 0);
  entra('d1', t, G + .55, P2 - .25); [...$('ch1').children].forEach((e, i) => {{ const a = G + .35 + i * .14;
    const p = pback(t, a, a + .34), o = prog(t, P2 - .25, P2 - .05); e.style.opacity = Math.min(lin(t, a, a + .1), 1 - o);
    e.style.transform = `translateY(${{(1-p)*24}}px) scale(${{.8 + .2*p}})`; }});
  entra('d2', t, P2 + .25, P3 - .25); [...$('ch2').children].forEach(e => {{ const a = P2 + .35;
    const p = pback(t, a, a + .34), o = prog(t, P3 - .25, P3 - .05); e.style.opacity = Math.min(lin(t, a, a + .1), 1 - o);
    e.style.transform = `scale(${{.8 + .2*p}})`; }});
  entra('dv', t, P3 + .2, TK);
  for (let i = 0; i < 4; i++) {{ const a = P3 + .55 + i * .35; pop('b' + i, t, a); $('b' + i).classList.toggle('on', t >= a + .2); }}
  pop('res', t, P3 + 1.95);
  entra('ex', t, G + .3, TK, 10);
  vis('tk', t, TK, FIM + .5); entra('tkt', t, TK, null, 26); entra('tkn', t, TK + .45, null, 14);
  sobe('fim', t, FIM);
}}
"""

def capa_grade():
    c = f"""{K.logo('tinta')}
  <div style="position:absolute;left:90px;top:420px;width:900px">
    <div class="eyebrow">A conta da semana</div>
    <div class="h1" style="font-size:124px;margin-top:30px;color:#fff">Quanto dá para gastar por semana?</div>
  </div>
  <div style="position:absolute;left:90px;top:1010px;width:900px;display:flex;gap:20px">
    {''.join(f'<div style="flex:1;height:250px;border-radius:30px;background:#192019;border:2px solid #262E27;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px"><span style="font-size:26px;font-weight:700;letter-spacing:.12em;color:{K.DARK_TEXTO}">SEMANA {i + 1}</span><span style="font-size:46px;font-weight:700;letter-spacing:-.04em;color:{A.MENTA}">R${NB}225</span></div>' for i in range(4))}
  </div>
  <div style="position:absolute;left:90px;top:1320px;width:900px;font-size:36px;font-weight:500;color:{K.DARK_TEXTO}">Salário, contas fixas, reserva e o resto pelas semanas.</div>"""
    return capa(c, "tinta")

if __name__ == "__main__":
    notas = [(G + .1, 72), (G + 1.0, 69), (P2 + .5, 76), (P3 + .55, 79), (P3 + .9, 81), (P3 + 1.25, 84), (P3 + 1.6, 86), (P3 + 1.95, 88)]
    rodar("2026-12-01_trial-salario-a-conta-da-semana", VAR, pagina(corpo(), CSS, JS), DUR, capa_grade(),
          G, [P2, P3, TK, FIM], FIM, notas, 20261206 + (VAR == "B"))
