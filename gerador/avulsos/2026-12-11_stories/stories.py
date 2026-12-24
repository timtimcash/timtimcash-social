# -*- coding: utf-8 -*-
"""Stories animados com trilha original (11/12/2026). 1080 × 1920, 30 fps, 13,5 s, H.264 e AAC a -14 LUFS.

Um formato só, "Responda de cabeça", para o seguidor parar no Story:
  0 a 1,7 s   pergunta grande em tinta (legível desde o primeiro quadro)
  1,7 a 4,4   as duas respostas em cartões, com uma barra de "pense antes de ver"
  4,4 a 8,2   a resposta certa fica verde, a outra apaga, e o número da conta sobe
  8,2 a 10,4  a lição em verde suave, com a fonte ou o exemplo
  10,4 a 13,5 fechamento verde com o logotipo e o próximo passo
Zona segura dos Stories: nada importante acima de 280 px nem abaixo de 1600 px (a barra de resposta fica embaixo).
Os fatos de cada Story estão nos FATOS.md das semanas (fonte oficial e data) e no LEIAME desta pasta.

python3 stories.py                 # todos
python3 stories.py 2026-12-18      # um
REEL_PREVIA="0.5 3 5.2 7.6 9.4 12.5" python3 stories.py 2026-12-18   # quadros soltos para conferir
Saída: saida/<pasta>/story.mp4 (copiar para posts/<pasta>/story.mp4).
"""
import os, sys, shutil
AQUI = os.path.dirname(os.path.abspath(__file__))
LOTE1 = os.path.join(AQUI, "..", "2026-11-30_crescimento-lote1")
sys.path.insert(0, LOTE1)
from lote_comum import K, A, pagina                  # noqa: E402
from reels_janfev_som import trilha                  # noqa: E402

NB = "\u00a0"
DUR, G, R, TK, FIM = 13.5, 1.7, 4.4, 8.2, 10.4
SAIDA = os.path.join(AQUI, "saida"); TRAB = os.path.join(AQUI, "trabalho")

# ---------------------------------------------------------------- os Stories
# cada um: pasta, sobretítulo, pergunta (gancho), pergunta curta (no alto da cena), respostas (a certa marcada com *),
# rótulo e número da conta (número: (valor, casas, prefixo, sufixo) para subir, ou texto fixo), duas linhas de explicação,
# lição, nota (fonte ou exemplo), fechamento (nome, linha, pílula), tom e andamento da trilha.
ST = [
    dict(pasta="2026-12-18_story-13o-segunda-parcela", eb="13º salário · 2ª parcela",
         gancho="2ª parcela do 13º: <b>maior ou menor</b> que a 1ª?", curta="A 2ª parcela do 13º vem…",
         op=["Maior que a 1ª", "*Menor que a 1ª"],
         rot="2ª parcela, no exemplo", num=(2433.36, 2, "R$" + NB, ""),
         l1="A 1ª foi de R$" + NB + "4.980,00.", l2="Na 2ª saem o INSS e o IR do 13º inteiro: −R$" + NB + "2.546,64.",
         licao="A lei diz até <b>20/12</b>. Em 2026, é um domingo: confira a data com a empresa.",
         nota="Exemplo: salário de R$" + NB + "9.960, sem dependentes. Lei 4.749/1965, art. 1º.",
         fim=("Dê um destino antes de gastar.", "Reserva, dívida cara e as contas de janeiro, em Pendentes. No plano Grátis do timtimcash.", "Link na bio"),
         tom=0, bpm=112),
    dict(pasta="2027-01-05_story-material-de-uso-coletivo", eb="Material escolar",
         gancho="A escola pode pedir <b>papel higiênico</b> na lista?", curta="Papel higiênico na lista de material:",
         op=["A escola pode pedir", "*A escola não pode pedir"],
         rot="Material de uso coletivo", num="Não entra na lista.",
         l1="Papel higiênico, copos descartáveis, produtos de limpeza e material de escritório.",
         l2="O custo já vai na mensalidade.",
         licao="Lista com uso coletivo? <b>Converse com a escola</b> e, se precisar, procure o Procon.",
         nota="Lei 12.886/2013; Procon-SP, folheto Material Escolar.",
         fim=("Amanhã no perfil: o que a escola não pode pedir.", "E o ano escolar inteiro numa conta, no timtimcash.", "Quarta, 06/01"),
         tom=2, bpm=108),
    dict(pasta="2027-01-12_story-a-vista-ou-10x", eb="Liquidação de janeiro",
         gancho="R$" + NB + "1.000: <b>10% à vista</b> ou 10x sem juros?", curta="Qual sai mais barato?",
         op=["*R$" + NB + "900 à vista", "10x de R$" + NB + "100"],
         rot="O juro escondido no 10x", num=(1.96, 2, "", "% ao mês"),
         l1="Pagar R$" + NB + "100 por 10 meses em vez de R$" + NB + "900 hoje.", l2="Cerca de 26,3% ao ano.",
         licao="Parcelar só compensa se o seu dinheiro render <b>mais que isso</b> enquanto espera.",
         nota="Conta: R$" + NB + "900 hoje contra 10 parcelas de R$" + NB + "100, a 1ª em 30 dias.",
         fim=("Faça a conta da sua compra.", "Calculadoras do timtimcash, aba Financiamento. Grátis e sem cadastro.", "timtimcash.com/calculadoras"),
         tom=-2, bpm=116),
    dict(pasta="2027-01-19_story-iof-da-remessa", eb="Investimento no exterior",
         gancho="IOF da remessa: <b>1,1% ou 3,5%</b>?", curta="Mandar dólar para a sua conta lá fora paga…",
         op=["*1,1% se for para investir", "3,5% em qualquer caso"],
         rot="Diferença em US$" + NB + "4.000", num=(484.80, 2, "R$" + NB, ""),
         l1="Para investir: 1,1%, R$" + NB + "222,20.", l2="Para ter dinheiro lá fora, sem ser investimento: 3,5%, R$" + NB + "707,00.",
         licao="A finalidade da remessa <b>muda o IOF</b>. Confira no contrato de câmbio.",
         nota="Exemplo: US$" + NB + "4.000 a R$" + NB + "5,05. Decreto 6.306/2007, art. 15-B (Decreto 12.499/2025).",
         fim=("Cada remessa, com o câmbio que custou.", "Remessas ao exterior, no timtimcash Premium.", "Link na bio"),
         tom=3, bpm=104),
    dict(pasta="2027-01-26_story-fevereiro-em-semanas", eb="Fevereiro de 2027",
         gancho="R$" + NB + "2.000 de mercado em fevereiro: <b>quanto por semana?</b>", curta="Fevereiro de 2027, por semana:",
         op=["R$" + NB + "450 por semana", "*R$" + NB + "500 por semana"],
         rot="4 semanas exatas", num=(500, 0, "R$" + NB, " por semana"),
         l1="Fevereiro de 2027 começa numa segunda e termina num domingo.", l2="28 dias: R$" + NB + "2.000 ÷ 4.",
         licao="Gaste pela <b>semana</b>, não pelo saldo: no fim do mês não sobra surpresa.",
         nota="Exemplo ilustrativo.",
         fim=("Segunda, 01/02: as datas de fevereiro.", "Carnaval, contas do dia 10 e o informe de rendimentos, no perfil.", "Segunda no perfil"),
         tom=-3, bpm=118),
    dict(pasta="2027-02-02_story-carnaval-e-feriado", eb="Carnaval",
         gancho="Carnaval é <b>feriado nacional</b>?", curta="Carnaval, pela lei federal:",
         op=["É feriado nacional", "*Não é feriado nacional"],
         rot="No governo federal", num="Ponto facultativo.",
         l1="Nenhuma lei federal declara o Carnaval feriado.", l2="Feriado só onde a lei do estado ou da cidade disser.",
         licao="Vai ter folga? Separe <b>antes</b> o dinheiro da folia.",
         nota="Lei 9.093/1995; Lei 662/1949; Portaria MGI 11.460/2025 (regra de 2026).",
         fim=("Sexta, 05/02: o envelope do Carnaval.", "Quando acabar, acabou. No perfil do timtimcash.", "Sexta no perfil"),
         tom=5, bpm=112),
    dict(pasta="2027-02-16_story-informe-de-rendimentos", eb="Imposto de renda 2027",
         gancho="Informe de rendimentos: a empresa entrega <b>até quando?</b>", curta="O prazo do informe de rendimentos:",
         op=["*Até 26/02", "Até 31/03"],
         rot="Último dia útil de fevereiro", num="Sexta, 26/02.",
         l1="Vale para empresa, banco e corretora.", l2="Chegou? Guarde junto dos recibos de saúde e educação.",
         licao="Confira o informe com o que você <b>lançou no ano</b>.",
         nota="Receita Federal: IN RFB 2.060/2021, art. 3º.",
         fim=("Segunda, 22/02: o que conferir no informe.", "No perfil do timtimcash.", "Segunda no perfil"),
         tom=-5, bpm=108),
]

CSS = f"""
/* 24/12/2026: gancho com o logotipo e a pergunta no maior corpo que cabe; o símbolo no alto das cenas; a resposta e a lição ocupam a altura */
#gk{{z-index:5}}
#gk .lg0{{position:absolute;left:90px;top:300px}}
#gkeb{{position:absolute;left:92px;top:470px}}
#gkt{{position:absolute;left:90px;top:530px;width:900px;font-size:156px;line-height:.98;font-weight:700;letter-spacing:-.052em;text-wrap:balance;transform-origin:0 0}}
#gk.tinta #gkt b{{color:{A.MENTA}}} #gk.verde #gkt b{{color:{A.SOFT}}} #gk.suave #gkt b{{color:{A.BRAND_DEEP}}}
#gkp{{position:absolute;left:90px;top:1500px;width:900px;font-size:34px;font-weight:600;letter-spacing:-.015em}}
#gkp .t0{{margin-top:20px;height:10px;border-radius:99px;overflow:hidden;background:rgba(255,255,255,.18)}} #gk.suave #gkp .t0{{background:rgba(6,95,70,.16)}}
#gkp i{{display:block;height:10px;width:0;border-radius:99px;background:{A.MENTA}}} #gk.verde #gkp i{{background:#fff}} #gk.suave #gkp i{{background:{A.BRAND}}}
.alto{{position:absolute;left:90px;top:296px;width:900px;height:44px;display:flex;align-items:center;justify-content:space-between}}
#corpo{{visibility:hidden}}
#tk{{z-index:4;visibility:hidden}}
#fim{{z-index:6}}
.q{{position:absolute;left:90px;top:390px;width:900px;font-size:76px;line-height:1.04;font-weight:700;letter-spacing:-.04em;text-wrap:balance;opacity:0}}
.op{{position:absolute;left:90px;width:900px;height:180px;border-radius:44px;background:#fff;border:4px solid {A.FIO};
  display:flex;align-items:center;gap:34px;padding:0 44px;opacity:0;box-shadow:0 14px 34px -18px rgba(15,20,16,.18)}}
.op .l{{flex:none;width:92px;height:92px;border-radius:50%;background:{A.BG};border:3px solid {A.FIO};display:flex;align-items:center;
  justify-content:center;font-size:40px;font-weight:700;color:{A.MUTED}}}
.op .t{{font-size:54px;font-weight:700;letter-spacing:-.035em;line-height:1.05}}
#o0{{top:620px}} #o1{{top:824px}}
.op.certa{{background:{A.SOFT};border-color:{A.BRAND}}}
.op.certa .l{{background:{A.BRAND};border-color:{A.BRAND};color:#fff}}
#pense{{position:absolute;left:90px;top:1080px;width:900px;opacity:0}}
#pense .r{{font-size:32px;font-weight:600;color:{A.MUTED};letter-spacing:-.01em}}
#pense .trilho{{margin-top:22px;height:16px;border-radius:99px;background:{A.FIO};overflow:hidden}}
#pense .enche{{height:16px;width:0;border-radius:99px;background:{A.BRAND}}}
#res{{position:absolute;left:90px;top:1066px;width:900px;opacity:0}}
#rz{{width:900px}}
#res .rot{{font-size:34px;font-weight:600;color:{A.MUTED};letter-spacing:-.01em}}
#res .n{{margin-top:8px;font-size:112px;line-height:1.02;font-weight:700;letter-spacing:-.05em;color:{A.BRAND_DARK};
  font-variant-numeric:tabular-nums;font-feature-settings:'tnum';text-wrap:balance}}
#res .n.txt{{font-size:96px}}
#res .n .suf{{font-size:56px;letter-spacing:-.035em}}
.lx{{font-size:38px;line-height:1.28;font-weight:500;color:{A.INK};letter-spacing:-.02em;margin-top:14px;opacity:0;text-wrap:balance}}
.tk-t{{position:absolute;left:90px;top:430px;width:900px;font-size:136px;line-height:1.0;font-weight:700;letter-spacing:-.05em;text-wrap:balance}}
.tk-t b{{color:{A.BRAND_DEEP}}}
.tk-n{{position:absolute;left:90px;top:1470px;width:900px;padding-top:28px;border-top:3px solid rgba(6,95,70,.2);font-size:34px;line-height:1.35;font-weight:500;color:{A.BRAND_DEEP};letter-spacing:-.01em;text-wrap:balance}}
.check{{display:none}}
"""

JS = f"""
const G={G}, R={R}, TK={TK}, FIM={FIM};
function vis(id, t, a, b){{ $(id).style.visibility = (t >= a && (b === undefined || t < b)) ? 'visible' : 'hidden'; }}
function entra(id, t, a, b, dy){{ dy = dy===undefined ? 30 : dy; const e=$(id); const vin=pout(t,a,a+.3), vout=b ? prog(t,b,b+.22) : 0;
  e.style.opacity=Math.min(vin, 1-vout); e.style.transform=`translateY(${{(1-vin)*dy - vout*dy*.6}}px)`; }}
function gancho(t, fimG){{ vis('gk', t, 0, fimG); const p = lin(t, 0, fimG); $('gkt').style.transform = `scale(${{1 + .03*p}})`; $('gki').style.width = (900*p) + 'px'; }}
// corpo do texto: o maior que cabe na altura e no número de linhas
function ajusta(id, tams, linhas, alt, larg){{ const e = typeof id === 'string' ? $(id) : id; const g = document.createRange(); g.selectNodeContents(e); for (const f of tams) {{ e.style.fontSize = f + 'px'; const h = e.getBoundingClientRect().height, n = Math.round(h / (f * parseFloat(getComputedStyle(e).lineHeight) / parseFloat(getComputedStyle(e).fontSize)));
  if (h <= alt && n <= linhas && g.getBoundingClientRect().width <= larg) break; }} }}
function prepara(){{
  ajusta('gkt', [156, 148, 140, 132, 126, 120, 114, 108, 102, 96], 6, 850, 872); ajusta('tkt', [140, 132, 124, 116, 110, 104, 98, 92, 86], 7, 920, 896);
  ajusta('q', [76, 72, 68, 64, 60, 56], 2, 400, 896); document.querySelectorAll('.op .t').forEach(e => ajusta(e, [54, 51, 48, 45, 42, 40], 1, 400, 690));
  const z = $('rz'); let q = 1; const n = $('n'); if (n.dataset.v) contar('n', 9, 0, 1, 0, +n.dataset.v, +n.dataset.c, n.dataset.p, n.dataset.s);
  for (let k = 1; k <= 1.2; k += .02) {{ z.style.zoom = k; z.style.width = (900/k) + 'px'; if (z.getBoundingClientRect().height <= 545) q = k; else break; }} z.style.zoom = q; z.style.width = (900/q) + 'px'; }}
function render(t){{
  if (t === 0) prepara();          // o vídeo começa em render(0), já com a fonte carregada
  gancho(t, G);
  vis('corpo', t, G, TK + .01);
  entra('q', t, G, null, 24);
  ['o0','o1'].forEach((id, i) => {{ const a = G + .25 + i*.22; const p = pback(t, a, a + .4);
    const e = $(id); e.style.opacity = lin(t, a, a + .12) * (t >= R + .2 && !e.dataset.certa ? 1 - .62*prog(t, R + .2, R + .55) : 1);
    e.style.transform = `translateY(${{(1-p)*36}}px) scale(${{t >= R && e.dataset.certa ? 1 + .035*Math.sin(Math.PI*lin(t, R, R + .5)) : 1}})`;
    e.classList.toggle('certa', !!e.dataset.certa && t >= R); }});
  entra('pense', t, G + .7, R - .05, 16); $('enche').style.width = (900*lin(t, G + .8, R - .1)) + 'px';
  entra('res', t, R + .35, null, 22);
  if ($('n').dataset.v) {{ const d = $('n').dataset; contar('n', t, R + .4, R + 1.5, 0, +d.v, +d.c, d.p, d.s); }}
  entra('lx1', t, R + 1.3, null, 14); entra('lx2', t, R + 1.7, null, 14);
  vis('tk', t, TK, FIM + .5); entra('tkt', t, TK, null, 26); entra('tkn', t, TK + .45, null, 14);
  sobe('fim', t, FIM);
}}
"""


def fim_story(nome, linha, pilula):
    """Fechamento verde dos Stories: igual ao dos Reels, com a pílula do próximo passo no lugar de "Link na bio"."""
    return f"""<div class="cena verde" id="fim" style="transform:translateY(1920px)">
  <div style="position:absolute;left:0;top:440px;width:1080px;display:flex;flex-direction:column;align-items:center;text-align:center">
    {A.logo_vertical("white", 280)}
    <div style="font-size:68px;font-weight:700;letter-spacing:-.045em;line-height:1.06;margin-top:84px;width:880px;text-wrap:balance">{nome}</div>
    <div style="font-size:40px;font-weight:500;letter-spacing:-.02em;line-height:1.3;margin-top:30px;width:840px;text-wrap:balance">{linha}</div>
    <div style="margin-top:64px"><span class="pill">{pilula}</span></div>
  </div>
</div>"""


def gancho(s, fundo):
    var = {"tinta": "dark", "verde": "white", "suave": "color"}[fundo]
    return f"""<div class="cena {fundo}" id="gk"><div class="lg0">{A.logo_horizontal(var, 56)}</div>
  <div class="eyebrow" id="gkeb">{s["eb"]}</div><div id="gkt">{s["gancho"]}</div>
  <div id="gkp">Responda de cabeça<div class="t0"><i id="gki"></i></div></div></div>"""


FUNDO_TXT = {"tinta": "escuro", "verde": "verde", "suave": "verde-claro"}
_ORDEM = ["2027-01-05", "2027-01-12", "2027-01-26", "2027-02-02", "2027-02-16", "2027-03-02", "2027-01-19", "2027-03-16", "2027-03-23", "2027-03-30", "2027-04-06", "2027-04-13", "2027-04-20", "2027-04-27"]


def fundo_de(s):          # os ganchos alternam tinta, verde e verde-claro, na ordem de publicação (a de 19/01 sai em 09/03)
    d = s["pasta"][:10]
    return s.get("fundo") or (["tinta", "verde", "suave"][_ORDEM.index(d) % 3] if d in _ORDEM else "tinta")


def alto(eb, var="color"):
    return f'<div class="alto"><span class="eyebrow">{eb}</span>{A.logo(var, 56)}</div>'


def corpo(s):
    s = dict(s, **{k: K.sem_quebra(v) for k, v in s.items() if isinstance(v, str) and k != "pasta"}, op=[K.sem_quebra(o) for o in s["op"]], fim=tuple(K.sem_quebra(x) for x in s["fim"]))
    ops = ""
    for i, o in enumerate(s["op"]):
        certa = o.startswith("*")
        ops += f'<div class="op" id="o{i}"{" data-certa=1" if certa else ""}><span class="l">{"AB"[i]}</span><span class="t">{o.lstrip("*")}</span></div>'
    if isinstance(s["num"], tuple):
        v, c, p, su = s["num"]
        n = f'<div class="n"><span id="n" data-v="{v}" data-c="{c}" data-p="{p}" data-s=""></span><span class="suf">{su}</span></div>'
    else:
        n = f'<div class="n txt" id="n">{s["num"]}</div>'
    nome, linha, pil = s["fim"]
    return f"""
{gancho(s, fundo_de(s))}
<div class="cena papel" id="corpo">{alto(s["eb"])}
  <div class="q" id="q">{s["curta"]}</div>
  {ops}
  <div id="pense"><div class="r">Pense antes de ver a resposta.</div><div class="trilho"><div class="enche" id="enche"></div></div></div>
  <div id="res"><div id="rz"><div class="rot">{s["rot"]}</div>{n}<div class="lx" id="lx1">{s["l1"]}</div><div class="lx" id="lx2">{s["l2"]}</div></div></div>
</div>
<div class="cena suave" id="tk">{alto("Para guardar")}
  <div class="tk-t" id="tkt">{s["licao"]}</div>
  <div class="tk-n" id="tkn">{s["nota"]}</div>
</div>
{fim_story(nome, linha, pil)}
"""


def fazer(s, ordem):
    pasta = os.path.join(SAIDA, s["pasta"]); trab = os.path.join(TRAB, s["pasta"])
    html = pagina(corpo(s), CSS, JS)
    K.executar(html, DUR, pasta, trab)
    if os.environ.get("REEL_PREVIA"):
        return
    pronto = os.path.join(os.environ.get("REEL_SOM_PRONTO", "/x"), s["pasta"], "story.mp4")          # reaproveita a trilha já aprovada
    notas = [(G + .25, 69), (G + .47, 72), (R, 79), (R + .4, 84), (R + 1.5, 88), (TK, 76)]
    wav = pronto if os.path.exists(pronto) else trilha(DUR, G, [R, TK, FIM], FIM, 20261211 + ordem, os.path.join(trab, "trilha.wav"), notas, s["tom"], s["bpm"])
    video = os.path.join(pasta, "reel.mp4"); final = os.path.join(pasta, "story.mp4")
    import subprocess
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{DUR:.3f}", "-movflags", "+faststart",
                    "-use_editlist", "0", final], check=True)
    os.remove(video)
    for extra in ("capa.jpg",):
        if os.path.exists(os.path.join(pasta, extra)): os.remove(os.path.join(pasta, extra))
    print("pronto", final, flush=True)


if __name__ == "__main__":
    for i, s in enumerate(ST):
        if not sys.argv[1:] or s["pasta"][:10] in sys.argv[1:]:
            fazer(s, i)
