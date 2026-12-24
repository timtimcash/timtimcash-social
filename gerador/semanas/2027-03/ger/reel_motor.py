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
sys.path.insert(0, os.path.join(REPO, "semanas", "2026-11", "kit"))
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

ESC = 900 / 780          # escala da janela
ALT_JANELA = 950         # altura da janela, na medida do kit (950 × 1,1538 = 1.096 px, até 1.648)
CSS = f"""
#h{{z-index:5}}
#h .eyebrow{{position:absolute;left:92px;top:300px}}
#h .q{{position:absolute;left:90px;top:356px;width:900px;font-size:104px;line-height:1.0;font-weight:700;letter-spacing:-.05em;color:#fff;text-wrap:balance}}
#h .q b{{color:{A.MENTA};font-weight:700}}
.x{{position:absolute;left:90px;width:900px}}
.x[data-a]{{opacity:0}}
[data-a]:not([data-conta]):not([data-larg]):not([data-alt]){{opacity:0}}
.qd{{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;visibility:hidden}}
.qd.papel{{z-index:3}} .qd.tinta,.qd.suave{{z-index:4}}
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
/* 24/12/2026: a tela real ocupa a largura do texto (900 px); a janela de 780 px do kit cresce 1,1538 vezes */
.nota{{left:92px;top:506px}}
.janela{{left:90px;top:552px;height:{ALT_JANELA}px;transform-origin:0 0}}
.marca{{position:absolute;right:90px;top:286px}}
"""

JS = r"""
function anima(t){
  document.querySelectorAll('[data-a]').forEach(e => {
    const c = e.closest('[data-t0]'); const t0 = c ? parseFloat(c.dataset.t0) : 0;
    const a = t0 + parseFloat(e.dataset.a) - (e.closest('#h') ? .5 : e.closest('.qd') ? .28 : 0), b = e.dataset.b ? t0 + parseFloat(e.dataset.b) : 0, d = parseFloat(e.dataset.d || .4);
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
// janela da tela real. Mesma imagem da cena anterior: a câmera corre dentro da janela. Imagem nova: a janela entra pela direita e empurra a anterior.
function janelaM(c, t){ const e = $(c.j), n = $(c.n), fimc = c.fim ? 1e9 : c.b + .05; let x = 0, y = 0, o = 1;
  if (t < c.a || (t >= fimc + (c.prox === 'empurra' ? .5 : c.prox ? 0 : .4))) { e.style.opacity = 0; n.style.opacity = 0; return; }
  if (c.ant === 'empurra') x = 1080*(1-prog(t, c.a, c.a+.5)); else if (c.ant === 'gancho') y = 70*(1-pout(t, c.a, c.a+.6)); else if (!c.ant) { const v = prog(t, c.a, c.a+.55); y = (1-v)*80; o = v; }
  if (!c.fim && t > (c.prox ? fimc : c.b-.05)) { if (c.prox === 'empurra') x = -1080*prog(t, fimc, fimc+.5); else if (!c.prox) { const s = prog(t, c.b-.05, c.b+.2); o = 1-s; y = -s*40; } }
  e.style.opacity = o; e.style.transform = `translate(${x}px,${y}px) scale(${ESC})`;
  n.style.opacity = c.ant && c.ant !== 'gancho' ? (t < fimc ? 1 : (c.prox ? 0 : o)) : (t < fimc || !c.prox ? o : 0); n.style.transform = `translateY(${c.ant && c.ant !== 'gancho' ? 0 : y}px)`; }
function render(t){
  anima(t); saiCima('h', t, G);
  CENAS.forEach(c => {
    if (c.tipo === 'tela'){
      titulo(c.t, t, c.ant === 'gancho' ? c.a - .3 : c.a, c.fim ? 0 : c.b); janelaM(c, t);
      let topo = c.ant === 'corre' ? c.topo0 + (c.topo-c.topo0)*prog(t, c.a, c.a+.7) : c.topo; (c.pans || []).forEach(p => { topo += (p[0]-topo)*prog(t, c.a+p[1], c.a+p[2]); }); pan(c.s, topo);
      c.aneis.forEach(r => anel(r.id, t, c.a+r.a, r.b ? c.a+r.b : (c.fim ? 0 : c.b)));
      if (c.troca){ let k = 0; c.troca.forEach(([ti, kk]) => { if (t >= c.a+ti) k = kk; }); so(c.ids, k); }
      (c.toques || []).forEach(q => toque(q.id, t, c.a+q.t));
    } else {
      // quadro: o texto sai antes de o próximo entrar; se a cor de fundo muda, o novo sobe por cima do anterior
      const e = $(c.q), sobe_ = c.muda === 'entra' || c.muda === 'ambos', espera = c.muda === 'sai' || c.muda === 'ambos';
      const vin = sobe_ ? 1 : c.primeiro ? 1 : prog(t, c.a, c.a+.2), vout = c.fim || espera ? 0 : prog(t, c.b-.2, c.b+.02);
      const y = sobe_ ? 1920*(1-prog(t, c.a-.05, c.a+.4)) : 0;
      e.style.opacity = Math.min(vin, 1-vout); e.style.transform = y ? `translateY(${y}px)` : 'none';
      e.style.visibility = (t >= (c.primeiro ? c.a-.4 : c.a-.05) && (c.fim || t < c.b + (espera ? .5 : .04))) ? 'visible' : 'hidden';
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


def enquadra(c, pasta, i):
    """O alto da janela em cada cena: se um anel passar da borda de baixo, a tela sobe o necessário."""
    vis, topo = ALT_JANELA / 2, c["topo"]
    if c.get("pans") or not c.get("aneis"): return topo
    y0 = min(x[0][1] for x in c["aneis"]); y1 = max(x[0][1] + x[0][3] for x in c["aneis"])
    if y1 - topo > vis - 14: topo = min(y1 - vis + 14, y0 - 12)
    if y1 - topo > vis: print("ATENCAO anel fora da janela", pasta, i, y0, y1, topo)
    return round(topo, 1)


def montar(r):
    """Devolve (html, capa_html, dur, eventos, tempos das cenas)."""
    G = r["gancho"].get("dur", 2.6)
    nb = K.sem_quebra     # o valor não se separa do "R$" no fim da linha
    r = dict(r); r["gancho"] = dict(r["gancho"], frase=nb(r["gancho"]["frase"])); r["capa"] = dict(r["capa"], titulo=nb(r["capa"]["titulo"]))
    r["cenas"] = [dict(c, **{k: nb(c[k]) for k in ("tit", "html") if c.get(k)}) for c in r["cenas"]]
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
            cenas_js.append(dict(tipo="tela", t=f"t{i}", j=f"j{i}", n=f"n{i}", s=f"s{i}", a=round(a, 3), b=round(b, 3), fim=ult, topo=enquadra(c, r["pasta"], i), pans=c.get("pans", []), imgs=imgs,
                                 aneis=[dict(id=f"a{i}_{k}", a=x[1], b=x[2]) for k, x in enumerate(an)], ids=ids, troca=c.get("troca"),
                                 toques=[dict(id=f"{i}_{k}", t=x[2]) for k, x in enumerate(tq)]))
        else:
            fundo = c.get("fundo", "papel")
            tit = f'<div class="tit">{c["tit"]}</div>' if c.get("tit") else ""
            bloco = f'<div class="qd {fundo}" id="q{i}" data-t0="{a:.3f}">{tit}{c["html"]}</div>'
            (extras if fundo != "papel" else corpo_base).append(bloco)
            cenas_js.append(dict(tipo="quadro", primeiro=i == 1, fundo=fundo, q=f"q{i}", a=round(a, 3), b=round(b, 3), fim=ult))
        t = b + .05
    if cenas_js[0]["tipo"] == "tela": cenas_js[0]["ant"] = "gancho"        # a primeira tela já está lá quando o gancho sobe
    for p, c in zip(cenas_js, cenas_js[1:]):                 # como uma cena de tela passa para a outra
        if p["tipo"] == c["tipo"] == "tela":
            p["prox"] = c["ant"] = "corre" if p["imgs"][-1] == c["imgs"][0] else "empurra"
            c["topo0"] = p["pans"][-1][0] if p["pans"] else p["topo"]
        elif c["tipo"] == "quadro" and c["fundo"] != p.get("fundo", "papel"):
            c["muda"] = "entra"
            if p["tipo"] == "quadro": p["muda"] = "ambos" if p.get("muda") == "entra" else "sai"
    FIM = round(t - .05, 3); DUR = round(FIM + FECHO, 2)
    g = r["gancho"]
    corpo = f"""
<div class="cena papel" id="c">{''.join(corpo_base)}</div>
{''.join(extras)}
<div class="cena tinta" id="h" data-t0="0"><div class="marca">{A.logo("dark", 58)}</div><div class="eyebrow">{g["eb"]}</div><div class="q" style="{g.get('estilo', '')}">{g["frase"]}</div>{g.get("extra", "")}</div>
{K.fim(*r["fim"])}"""
    js = f"const G={G}, FIM={FIM}, ESC={ESC:.5f};\nconst CENAS={json.dumps(cenas_js)};\n{''.join(poe)}\n" + JS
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
    if os.environ.get("REEL_PREVIA", "").startswith("auto"):          # começo, fim do gancho, o meio e o fim de cada cena, fechamento
        ts = [0, G - .1] + [x for a, b in zip(eventos, eventos[1:]) for x in (a + .3, a + (b - a) * .55, b - .3)] + [FIM + 1.2]
        os.environ["REEL_PREVIA"] = " ".join(f"{x:.2f}" for x in ts); r["_auto"] = True
    saida = os.path.join(BASE, r["pasta"]); trab = os.path.join(TRAB, r["pasta"])
    K.executar(html, DUR, saida, trab, capa_html=capa_html)
    if os.environ.get("REEL_PREVIA") or os.environ.get("REEL_CAPA"):
        if r.get("_auto"): os.environ["REEL_PREVIA"] = "auto"
        print(r["pasta"], "dur", DUR, "cenas", [round(e, 2) for e in eventos]); return DUR
    notas = [(e + .25, n) for e, n in zip(eventos[:-1], [72, 76, 79, 84, 86, 88])]
    pronto = os.path.join(os.environ.get("REEL_SOM_PRONTO", "/x"), r["pasta"], "reel.mp4")          # reaproveita a trilha já aprovada, sem mudar um segundo
    wav = pronto if os.path.exists(pronto) else trilha(DUR, G, eventos, FIM, r["semente"], os.path.join(trab, "trilha.wav"), notas, r.get("tom", 0), r.get("bpm", 110))
    video = os.path.join(saida, "reel.mp4"); final = os.path.join(saida, "video.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{DUR:.3f}", "-movflags", "+faststart",
                    "-use_editlist", "0", final], check=True)
    os.replace(final, video)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "30", "-preset", "veryfast",
                    "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", os.path.join(saida, "previa.mp4")], check=True)
    print("pronto", video, "dur", DUR, flush=True)
    return DUR
