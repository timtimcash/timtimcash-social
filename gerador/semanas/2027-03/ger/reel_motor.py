# -*- coding: utf-8 -*-
"""Motor dos Reels de março e abril de 2027 (1080 x 1920, 30 fps), por cima do kit aprovado (reelkit.py e equipes/jr/comum.py).
Cada Reel é um roteiro em dados: gancho em tinta (legível no primeiro quadro), cenas (tela real com anéis e panorâmica, ou um
quadro desenhado com números que entram) e o fechamento verde. A trilha é a mesma mesa de som dos Reels de janeiro e fevereiro
(reels_janfev_som.trilha), a -14 LUFS, com tom e andamento por vídeo.

    from reel_motor import *
    reel(dict(pasta=..., capa=..., gancho=..., cenas=[...], fim=(nome, linha), semente=..., tom=0, bpm=110))
REEL_PREVIA="0.3 2 5 9" grava só quadros soltos em trabalho/<pasta>/previa/ (e a capa).
Zona segura: nada importante acima de 270 px nem abaixo de 1600 px.
"""
import os, sys, json, subprocess
REPO = "/home/claude/timtimcash-social/gerador"
sys.path.insert(0, os.path.join(REPO, "semanas", "2027-01", "equipes", "jr"))
sys.path.insert(0, os.path.join(REPO, "avulsos", "2026-11-30_crescimento-lote1"))
import comum as C                                   # noqa: E402
from reels_janfev_som import trilha                 # noqa: E402
K, A = C.K, C.A
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get("MARABR_SAIDA") or os.path.join(os.path.dirname(AQUI), "saida")
TRAB = os.path.join(os.path.dirname(AQUI), "trabalho")
TELAS = os.environ.get("MARABR_TELAS") or os.path.join(os.path.dirname(AQUI), "telas")
NB = " "
DT = K.DARK_TEXTO
FECHO = 2.75

CSS = f"""
#h{{z-index:5}}
#h .eyebrow{{position:absolute;left:92px;top:300px}}
#h .q{{position:absolute;left:90px;top:356px;width:900px;font-size:104px;line-height:1.0;font-weight:700;letter-spacing:-.05em;color:#fff;text-wrap:balance}}
#h .q b{{color:{A.MENTA};font-weight:700}}
.x{{position:absolute;left:90px;width:900px}}
.x[data-a]{{opacity:0}}
[data-a]:not([data-conta]):not([data-larg]):not([data-alt]){{opacity:0}}
.qd{{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;visibility:hidden}}
.qd.tinta,.qd.suave,.qd.papel{{z-index:3}}
.qd .tit{{opacity:1}}
.bn{{font-weight:700;letter-spacing:-.06em;line-height:.95;font-variant-numeric:tabular-nums;white-space:nowrap}}
.rt{{font-size:40px;font-weight:600;letter-spacing:-.02em;color:{A.MUTED}}}
.tinta .rt{{color:{DT}}}
.suave .rt{{color:{A.BRAND_DEEP}}}
.pq{{font-size:32px;font-weight:500;color:{A.MUTED};letter-spacing:-.01em;line-height:1.3}}
.tinta .pq{{color:{DT}}}
.trilho{{height:72px;border-radius:36px;background:#232B24;overflow:hidden}}
.papel .trilho,.suave .trilho{{background:{A.FIO}}}
.trilho i{{display:block;height:100%;width:0;border-radius:36px;background:{A.MENTA}}}
.tit{{font-size:64px}}
.janela.curta{{height:var(--h)}}
"""

JS = r"""
function anima(t){
  document.querySelectorAll('[data-a]').forEach(e => {
    const c = e.closest('[data-t0]'); const t0 = c ? parseFloat(c.dataset.t0) : 0;
    const a = t0 + parseFloat(e.dataset.a), b = e.dataset.b ? t0 + parseFloat(e.dataset.b) : 0, d = parseFloat(e.dataset.d || .4);
    if (e.dataset.conta !== undefined){ const [v0,v1,casas,pre,suf] = e.dataset.conta.split('|'); const p = pout(t,a,a+d);
      e.textContent = pre + fmt((+v0) + ((+v1)-(+v0))*p, +casas) + suf; return; }
    if (e.dataset.larg !== undefined){ e.style.width = (parseFloat(e.dataset.larg)*pout(t,a,a+d))+'px'; return; }
    if (e.dataset.alt !== undefined){ e.style.height = (parseFloat(e.dataset.alt)*pout(t,a,a+d))+'px'; return; }
    const vout = b ? prog(t,b,b+.3) : 0;
    if (e.dataset.pop !== undefined){ const p = pback(t,a,a+.45); e.style.opacity = Math.min(lin(t,a,a+.15), 1-vout); e.style.transform = `scale(${.6+.4*p})`; return; }
    const dy = e.dataset.dy === undefined ? 30 : parseFloat(e.dataset.dy); const vin = pout(t,a,a+d);
    e.style.opacity = Math.min(vin, 1-vout); e.style.transform = `translateY(${(1-vin)*dy - vout*dy*.5}px)`;
  });
}
function render(t){
  anima(t); saiCima('h', t, G);
  CENAS.forEach(c => {
    if (c.tipo === 'tela'){
      titulo(c.t, t, c.a, c.fim ? 0 : c.b); janela(c.j, t, c.a, c.fim ? 0 : c.b); janela(c.n, t, c.a, c.fim ? 0 : c.b);
      let topo = c.topo; (c.pans || []).forEach(p => { topo += (p[0]-topo)*prog(t, c.a+p[1], c.a+p[2]); }); pan(c.s, topo);
      c.aneis.forEach(r => anel(r.id, t, c.a+r.a, r.b ? c.a+r.b : (c.fim ? 0 : c.b)));
      if (c.troca){ let k = 0; c.troca.forEach(([ti, kk]) => { if (t >= c.a+ti) k = kk; }); so(c.ids, k); }
      (c.toques || []).forEach(q => toque(q.id, t, c.a+q.t));
    } else {
      const e = $(c.q); const vin = prog(t, c.a, c.a+.3), vout = c.fim ? 0 : prog(t, c.b, c.b+.3);
      e.style.opacity = Math.min(vin, 1-vout); e.style.visibility = (t >= c.a-.02 && t < c.b+.32) ? 'visible' : 'hidden';
    }
  });
  sobe('fim', t, FIM);
}
"""


def tela_path(pasta, nome):
    return os.path.join(TELAS, pasta, nome)


def caixas(pasta):
    return json.loads(open(os.path.join(TELAS, pasta, "caixas.json"), encoding="utf-8").read().replace(" ", " ").replace(" ", " "))


def din(v, **k):
    return C.din(v, **k)


def montar(r):
    """Devolve (html, capa_html, dur, eventos, tempos das cenas)."""
    G = r["gancho"].get("dur", 2.6)
    nb = lambda h: h.replace("R$ ", "R$\u00a0").replace("US$ ", "US$\u00a0")     # o valor não se separa do "R$" no fim da linha
    r = dict(r); r["gancho"] = dict(r["gancho"], frase=nb(r["gancho"]["frase"])); r["capa"] = dict(r["capa"], titulo=nb(r["capa"]["titulo"]))
    r["cenas"] = [dict(c, tit=nb(c["tit"])) if c.get("tit") else c for c in r["cenas"]]
    corpo_base, extras, cenas_js, poe = [], [], [], []
    t = G + .05
    n = len(r["cenas"])
    for i, c in enumerate(r["cenas"], 1):
        a, b = t, t + c["dur"]; ult = i == n
        if c["tipo"] == "tela":
            imgs = c["img"] if isinstance(c["img"], (list, tuple)) else [c["img"]]
            ids = [f"f{i}_{k}" for k in range(len(imgs))]
            an = c.get("aneis", []); tq = c.get("toques", [])
            extra = "".join(f'<div class="anel {x[3] if len(x) > 3 else ""}" id="a{i}_{k}"></div>' for k, x in enumerate(an)) + K.toques(*[f"{i}_{k}" for k in range(len(tq))])
            hj = c.get("janela_alt"); estilo = f' style="height:{hj}px;top:{c.get("janela_top", 600)}px"' if hj else ""
            corpo_base.append(f'<div class="tit" id="t{i}">{c["tit"]}</div><div class="nota" id="n{i}">{c.get("nota", K.NOTA)}</div>'
                              f'<div class="janela" id="j{i}"{estilo}>{C.camadas("s" + str(i), list(zip(ids, imgs)), extra)}</div>')
            for k, x in enumerate(an): poe.append(f"poeAnel('a{i}_{k}', {json.dumps([round(v, 1) for v in x[0][:4]])}, {x[4] if len(x) > 4 else 10});")
            for k, x in enumerate(tq): poe.append(f"poeToque('{i}_{k}', {x[0]}, {x[1]});")
            cenas_js.append(dict(tipo="tela", t=f"t{i}", j=f"j{i}", n=f"n{i}", s=f"s{i}", a=round(a, 3), b=round(b, 3), fim=ult, topo=c["topo"], pans=c.get("pans", []),
                                 aneis=[dict(id=f"a{i}_{k}", a=x[1], b=x[2]) for k, x in enumerate(an)], ids=ids, troca=c.get("troca"),
                                 toques=[dict(id=f"{i}_{k}", t=x[2]) for k, x in enumerate(tq)]))
        else:
            fundo = c.get("fundo", "papel")
            tit = f'<div class="tit">{c["tit"]}</div>' if c.get("tit") else ""
            bloco = f'<div class="qd {fundo}" id="q{i}" data-t0="{a:.3f}">{tit}{c["html"]}</div>'
            (extras if fundo != "papel" else corpo_base).append(bloco)
            cenas_js.append(dict(tipo="quadro", q=f"q{i}", a=round(a, 3), b=round(b, 3), fim=ult))
        t = b + .05
    FIM = round(t - .05, 3); DUR = round(FIM + FECHO, 2)
    g = r["gancho"]
    corpo = f"""
<div class="cena papel" id="c">{''.join(corpo_base)}</div>
{''.join(extras)}
<div class="cena tinta" id="h" data-t0="0"><div class="eyebrow">{g["eb"]}</div><div class="q" style="{g.get('estilo', '')}">{g["frase"]}</div>{g.get("extra", "")}</div>
{K.fim(*r["fim"])}"""
    js = f"const G={G}, FIM={FIM};\nconst CENAS={json.dumps(cenas_js)};\n{''.join(poe)}\n" + JS
    html = C.pagina(corpo, CSS + r.get("css", ""), js)
    cp = r["capa"]; fundo = cp["fundo"]
    cor_t = {"papel": A.INK, "tinta": "#fff", "suave": A.INK, "verde": "#fff"}[fundo]
    capa_html = K.pagina_capa(f"""{K.logo(fundo)}
  <div class="eyebrow" style="position:absolute;left:90px;top:430px">{cp["eb"]}</div>
  <div class="h1" style="position:absolute;left:90px;top:494px;width:900px;font-size:{cp.get('tam', 124)}px;line-height:.97;color:{cor_t}">{cp["titulo"]}</div>
  {cp.get("extra", "")}""", CSS + r.get("css", ""), fundo=fundo)
    eventos = [c["a"] for c in cenas_js] + [FIM]
    return html, capa_html, DUR, G, FIM, eventos


def reel(r):
    html, capa_html, DUR, G, FIM, eventos = montar(r)
    saida = os.path.join(BASE, r["pasta"]); trab = os.path.join(TRAB, r["pasta"])
    K.executar(html, DUR, saida, trab, capa_html=capa_html)
    if os.environ.get("REEL_PREVIA"):
        print(r["pasta"], "dur", DUR, "cenas", [round(e, 2) for e in eventos]); return DUR
    notas = [(e + .25, n) for e, n in zip(eventos[:-1], [72, 76, 79, 84, 86, 88])]
    wav = trilha(DUR, G, eventos, FIM, r["semente"], os.path.join(trab, "trilha.wav"), notas, r.get("tom", 0), r.get("bpm", 110))
    video = os.path.join(saida, "reel.mp4"); final = os.path.join(saida, "video.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{DUR:.3f}", "-movflags", "+faststart",
                    "-use_editlist", "0", final], check=True)
    os.replace(final, video)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "30", "-preset", "veryfast",
                    "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", os.path.join(saida, "previa.mp4")], check=True)
    print("pronto", video, "dur", DUR, flush=True)
    return DUR
