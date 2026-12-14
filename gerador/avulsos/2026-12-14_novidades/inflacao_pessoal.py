# -*- coding: utf-8 -*-
"""Reel "Inflação pessoal" (14/12/2026) para 23/01/2027 (sábado), no lugar de "O seu 2026 numa cascata", com a mesma cor de capa
(tinta), para a regra das capas continuar valendo.

OS NÚMEROS VÊM DA TELA. Tela real: Inflação pessoal no celular, build 2026-12-14.4, relógio em 23/01/2027 10:00, plano Premium,
janela "12 meses" (telas/inflacao/celular-inflacao.png e caixas.json). Em 14/12/2026 o último IPCA publicado é o de novembro de
2026, então a janela vai de dez/25 a nov/26 (5,17% no exemplo, contra 4,82% do IPCA). O IPCA de dezembro de 2026 sai em
12/01/2027 (IBGE); nesse dia, refazer: buscar o calc_inflacao novo (o mesmo que o site lê) para a ferramenta de capturas,
fotografar de novo e rodar este arquivo. Com dezembro, "12 meses" vira janeiro a dezembro de 2026, e os textos (vídeo, capa,
legenda e texto alternativo) mudam sozinhos, porque saem das caixas medidas.

python3 inflacao_pessoal.py  |  REEL_PREVIA="0.2 2.6 5 9 13 17 20.5" python3 inflacao_pessoal.py
"""
import os, sys, json, re, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "semanas", "2027-01", "equipes", "jr"))
sys.path.insert(0, os.path.join(AQUI, "..", "2026-11-30_crescimento-lote1"))
import comum as C                                   # noqa: E402
from reels_janfev_som import trilha                 # noqa: E402
K, A = C.K, C.A

PASTA = "2027-01-23_reel-inflacao-pessoal"
TELAS = os.path.join(AQUI, "telas", "inflacao")
SAIDA = os.path.join(AQUI, "saida", PASTA)
TRAB = os.path.join(AQUI, "trabalho", "inflacao")
CX = json.load(open(os.path.join(TELAS, "caixas.json"), encoding="utf-8"))
NB = " "
txt = lambda s: s.replace(NB, " ")

# ---------------------------------------------------------------- os números, lidos da tela
K0, K1, K2 = [txt(k[0]) for k in CX["kpi"][:3]]
m = re.fullmatch(r"Sua inflação \| (\d+,\d\d)%", K0); MINHA = m.group(1)
m = re.fullmatch(r"(Acima|Abaixo) da inflação oficial \| ([+−-]\d+,\d\d) ponto", K1); LADO, DIF = m.group(1), m.group(2).lstrip("+−-")
m = re.fullmatch(r"Inflação oficial \(IPCA\) \| (\d+,\d\d)%", K2); IPCA = m.group(1)
f = lambda s: float(s.replace(",", "."))
assert abs(f(MINHA) - f(IPCA) - (1 if LADO == "Acima" else -1) * f(DIF)) < .006
FRASE = txt(CX["kpi"][3][0])
m = re.match(r"De (\w+) de (\d{4}) a (\w+) de (\d{4}),", FRASE); MES_A, ANO_A, MES_B, ANO_B = m.groups()
ANO_CHEIO = MES_A == "janeiro" and MES_B == "dezembro" and ANO_A == ANO_B
QUANDO = f"em {ANO_A}" if ANO_CHEIO else "em 12 meses"
PERIODO = f"de janeiro a dezembro de {ANO_A}" if ANO_CHEIO else f"de {MES_A} de {ANO_A} a {MES_B} de {ANO_B}"
CX1 = txt(CX["cx"][0][0])
m = re.match(r"A mesma cesta custa \| R\$ ([\d.]+) a (mais|menos) por mês", CX1); BOLSO, BOLSO_LADO = m.group(1), m.group(2)
T = txt(CX["texto"])
m = re.search(r"Veja no grupo em que você mais gasta, ([^:]+):", T); GRUPO = m.group(1)
m = re.search(r"Quanto você gasta\n(R\$ [\d,]+)\n.*?Quanto os preços subiram\n(\d+,\d\d%)\n.*?Quanto pesou para você\n(R\$ [\d,]+)", T, re.S)
G_GASTA, G_SUBIU, G_PESOU = m.groups()
assert "12 meses" in T and not [e for e in CX.get("erros", []) if "404" not in e]
caixa = lambda b: [round(b[0], 1), round(b[1], 1), round(b[2] - b[0], 1), round(b[3] - b[1], 1)]
KPI0, KPI1 = caixa(CX["kpi"][0][1:]), caixa(CX["kpi"][1][1:])
EQ = [caixa(b) for b in [CX["eq"]]][0]
BOLSO1 = caixa(CX["cx"][0][1:])
eqs = [l for l in CX.get("eqc", [])]

# ---------------------------------------------------------------- tempos (s)
H_SAI = 3.2
T1, T2, T3, T4 = (3.25, 7.6), (7.65, 11.6), (11.65, 15.2), (15.25, 18.95)
FIM = 19.0
DUR = round(FIM + 2.75, 2)
TOPO = {"s1": CX["ctr"][1] - 4, "s2": CX["eq"][1] - 150, "s3": CX["graf"][1] - 8, "s4": CX["bolso"][1] + 10}
assert CX["rsm"][1] + 230 < TOPO["s1"] + 500 and CX["eq"][3] < TOPO["s2"] + 500 and CX["graf"][3] < TOPO["s3"] + 500
assert CX["cx"][2][4] < TOPO["s4"] + 500 + 1

LARG = 800
MAXV = max(f(MINHA), f(IPCA)) * 1.08
CSS = f"""
#h{{background:{A.INK};color:#fff}}
#hEye{{position:absolute;left:92px;top:300px}}
#q{{position:absolute;left:90px;top:356px;width:900px;font-size:100px;line-height:1.0;font-weight:700;letter-spacing:-.05em;color:#fff;text-wrap:balance}}
#q b{{color:{A.MENTA}}}
.br{{position:absolute;left:90px;width:900px;opacity:0}}
.br .lb{{display:flex;align-items:baseline;justify-content:space-between;white-space:nowrap;font-size:42px;font-weight:600;letter-spacing:-.02em;color:{K.DARK_TEXTO}}}
.br .lb b{{font-size:92px;font-weight:700;letter-spacing:-.045em;color:#fff;font-variant-numeric:tabular-nums}}
.br .tr{{margin-top:16px;height:72px;border-radius:36px;background:#232B24;overflow:hidden}}
.br .tr i{{display:block;height:100%;width:0;border-radius:36px}}
#brI{{top:900px}} #brI .tr i{{background:#8A938B}}
#brM{{top:1170px}} #brM .tr i{{background:{A.MENTA}}} #brM .lb b{{color:{A.MENTA}}}
#hNota{{position:absolute;left:92px;top:1440px;width:900px;font-size:34px;font-weight:500;color:{K.DARK_TEXTO};opacity:0}}
.tit{{font-size:64px}}
"""

def jan(i, extra=""):
    return f'<div class="janela" id="j{i}">{C.camadas("s" + str(i), [("f" + str(i), os.path.join(TELAS, "celular-inflacao.png"))], extra)}</div>'

CORPO = f"""
<div class="cena papel" id="c">
  <div class="tit" id="t1">A Inflação pessoal faz a conta com <b>os seus gastos</b>.</div>
  <div class="nota" id="n1">{K.NOTA}</div>
  {jan(1, K.aneis("aK0", "aK1"))}
  <div class="tit" id="t2">Quanto você gasta, vezes <b>quanto subiu</b>. Grupo a grupo.</div>
  <div class="nota" id="n2">{K.NOTA}</div>
  {jan(2, K.aneis("aEq"))}
  <div class="tit" id="t3">Mês a mês, <b>ao lado do IPCA</b>.</div>
  <div class="nota" id="n3">{K.NOTA}</div>
  {jan(3)}
  <div class="tit" id="t4">No exemplo, a mesma cesta custa <b>R$ {BOLSO} a {BOLSO_LADO}</b> por mês.</div>
  <div class="nota" id="n4">{K.NOTA}</div>
  {jan(4, K.aneis("aB"))}
</div>

<div class="cena tinta" id="h">
  <div class="eyebrow" id="hEye">Inflação pessoal</div>
  <div id="q">O IPCA subiu {IPCA}% {QUANDO}. E os <b>seus preços</b>?</div>
  <div class="br" id="brI"><div class="lb"><span>IPCA, a média do país</span><b id="vI">0,00%</b></div><div class="tr"><i id="iI"></i></div></div>
  <div class="br" id="brM"><div class="lb"><span>No exemplo, os preços da casa</span><b id="vM">0,00%</b></div><div class="tr"><i id="iM"></i></div></div>
  <div id="hNota">{PERIODO[0].upper() + PERIODO[1:]}. Exemplo ilustrativo.</div>
</div>

{K.fim("Inflação pessoal no timtimcash Premium", "No computador ou no celular.")}
"""

JS = f"""
const H_SAI={H_SAI}, T1={list(T1)}, T2={list(T2)}, T3={list(T3)}, T4={list(T4)}, FIM={FIM};
const VI={f(IPCA)}, VM={f(MINHA)}, MAXV={MAXV:.4f};
poeAnel('aK0', {KPI0}, 8); poeAnel('aK1', {KPI1}, 8); poeAnel('aEq', {EQ}, 10); poeAnel('aB', {BOLSO1}, 10);
function render(t){{
  aparece('brI', t, .25, 0, 20, .3); aparece('brM', t, 1.05, 0, 20, .3); aparece('hNota', t, 1.7, 0, 14, .35);
  const pi = pout(t, .3, 1.1), pm = pout(t, 1.1, 1.9);
  $('vI').textContent = fmt(VI*pi, 2) + '%'; $('iI').style.width = (900*VI/MAXV*pi) + 'px';
  $('vM').textContent = fmt(VM*pm, 2) + '%'; $('iM').style.width = (900*VM/MAXV*pm) + 'px';
  saiCima('h', t, H_SAI);
  titulo('t1', t, T1[0], T1[1]); janela('j1', t, T1[0], T1[1]); janela('n1', t, T1[0], T1[1]); pan('s1', {TOPO["s1"]});
  anel('aK0', t, T1[0]+.8, T1[0]+2.3); anel('aK1', t, T1[0]+2.2, T1[1]);
  titulo('t2', t, T2[0], T2[1]); janela('j2', t, T2[0], T2[1]); janela('n2', t, T2[0], T2[1]); pan('s2', {TOPO["s2"]});
  anel('aEq', t, T2[0]+.9, T2[1]);
  titulo('t3', t, T3[0], T3[1]); janela('j3', t, T3[0], T3[1]); janela('n3', t, T3[0], T3[1]); pan('s3', {TOPO["s3"]});
  titulo('t4', t, T4[0], FIM-.05); janela('j4', t, T4[0], FIM-.05); janela('n4', t, T4[0], FIM-.05); pan('s4', {TOPO["s4"]});
  anel('aB', t, T4[0]+.8, FIM-.05);
  sobe('fim', t, FIM);
}}
"""


def capa():
    corpo = f"""{K.logo("tinta")}
  <div class="eyebrow" style="position:absolute;left:90px;top:430px">Inflação pessoal</div>
  <div class="h1" style="position:absolute;left:90px;top:494px;width:900px;font-size:132px;line-height:.96;color:#fff">Quanto subiu para você?</div>
  <div style="position:absolute;left:90px;top:900px;font-size:40px;font-weight:600;color:{K.DARK_TEXTO}">IPCA, {QUANDO}</div>
  <div style="position:absolute;left:84px;top:950px;font-size:150px;line-height:1;font-weight:700;letter-spacing:-.05em;color:#8A938B">{IPCA}%</div>
  <div style="position:absolute;left:90px;top:1170px;font-size:40px;font-weight:600;color:{K.DARK_TEXTO}">No exemplo, com os gastos da casa</div>
  <div style="position:absolute;left:84px;top:1220px;font-size:240px;line-height:1;font-weight:700;letter-spacing:-.06em;color:{A.MENTA}">{MINHA}%</div>"""
    return K.pagina_capa(corpo, "", fundo="tinta")


LEGENDA = (
    f"O IPCA subiu {IPCA}% {QUANDO}. E os seus preços?\n\n"
    "O IPCA mede a inflação com os gastos médios das famílias do país. A sua cesta tem outros pesos: quem gasta mais com escola "
    "sente mais a alta da escola; quem gasta menos com transporte sente menos a do combustível.\n\n"
    "No timtimcash, a Inflação pessoal faz a mesma conta com os seus gastos: separa o que você pagou nos 9 grupos do IPCA, aplica a "
    f"alta de cada grupo, segundo o IBGE, e soma. No exemplo, {PERIODO}, deu {MINHA}%: {DIF} ponto {'acima' if LADO == 'Acima' else 'abaixo'} "
    f"do IPCA. Na prática, a mesma cesta passou a custar R$ {BOLSO} a {BOLSO_LADO} por mês.\n\n"
    "Dá para ver a conta grupo a grupo, mês a mês e no período que você escolher.\n\n"
    "Qual grupo você acha que mais pesa na sua inflação: casa, mercado ou escola?\n\n"
    "A Inflação pessoal é do timtimcash Premium.\n\n"
    "Tela real do timtimcash, com dados de exemplo.\n\n"
    f"Fonte: IBGE, IPCA até {MES_B} de {ANO_B}.\n\n"
    "Acesse pelo navegador, no computador ou no celular: timtimcash.com\n\n"
    "#inflacao #ipca #inflacaopessoal #financaspessoais #timtimcash"
)
ALT = (f"Reel de 22 segundos, com trilha instrumental. Em fundo escuro: o IPCA subiu {IPCA}% {QUANDO}. E os seus preços? Duas barras "
       f"crescem: IPCA, a média do país, {IPCA}%; no exemplo, os preços da casa, {MINHA}%. {PERIODO[0].upper() + PERIODO[1:]}; exemplo "
       "ilustrativo. Depois, telas reais do timtimcash no celular, com dados de exemplo, na Inflação pessoal: o período de 12 meses, "
       f"Sua inflação, {MINHA}%, e {LADO.lower()} da inflação oficial, {DIF} ponto, ao lado da inflação oficial, {IPCA}%. A conta em três "
       f"passos, no grupo {GRUPO}: quanto você gasta, {G_GASTA} de cada R$ 100; vezes quanto os preços subiram, {G_SUBIU}; igual a "
       f"quanto pesou para você, {G_PESOU}. O gráfico mês a mês, com a sua inflação e o IPCA. No seu bolso: a mesma cesta custa "
       f"R$ {BOLSO} a {BOLSO_LADO} por mês. Fecha em verde: Inflação pessoal no timtimcash Premium, no computador ou no celular. Link na bio.")
assert len(ALT) <= 1000 and len(LEGENDA) < 2200 and "—" not in LEGENDA + ALT and "–" not in LEGENDA + ALT

HTML = C.pagina(CORPO, CSS, JS)

if __name__ == "__main__":
    K.executar(HTML, DUR, SAIDA, TRAB, capa_html=capa())
    if not os.environ.get("REEL_PREVIA"):
        notas = [(e + .25, n) for e, n in zip([T1[0], T2[0], T3[0], T4[0]], [72, 76, 79, 84])]
        wav = trilha(DUR, H_SAI, [T1[0], T2[0], T3[0], T4[0], FIM], FIM, 20270123, os.path.join(TRAB, "trilha.wav"), notas, -2, 108)
        video = os.path.join(SAIDA, "reel.mp4"); final = os.path.join(SAIDA, "video.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{DUR:.3f}", "-movflags", "+faststart",
                        "-use_editlist", "0", final], check=True)
        os.replace(final, video)
        print("pronto", video, flush=True)
    print(f"IPCA {IPCA} · sua {MINHA} · {LADO} {DIF} · {PERIODO} · bolso {BOLSO} · alt {len(ALT)} · legenda {len(LEGENDA)}")
