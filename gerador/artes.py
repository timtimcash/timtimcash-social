# -*- coding: utf-8 -*-
"""Biblioteca visual das artes do Instagram do timtimcash (1080x1350, 4:5).

Uso:  python3 gerador/render.py gerador/semanas/AAAA-MM-DD.py
Cada arquivo de semana define POSTS = {"AAAA-MM-DD_slug": funcao_que_retorna_lista_de_html}.
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.environ.get("INTER_TTF_DIR", "/tmp/inter/extras/ttf")
MARCA_DIR = os.path.join(ROOT, "marca")

# Cores do manual da marca (edição de setembro de 2026)
BRAND = "#059669"       # verde timtimcash: marca, "cash", botões, destaques
BRAND_DARK = "#047857"  # verde escuro: texto verde, receitas nos gráficos
BRAND_DEEP = "#065F46"  # verde profundo: texto sobre verde suave
SOFT = "#D1FAE5"        # verde suave: fundos de destaque, azulejos de ícone
MENTA = "#6EE7B7"
MENTA_CLARA = "#A7F3D0"
VERDE_LUZ = "#10B981"
BG = "#FBFAF6"          # papel claro (fundo do site)
INK = "#0F1410"         # tinta: "timtim", títulos
MUTED = "#4D524A"       # texto de apoio do site
FIO = "#ECE9E0"         # fios e divisões
NEUTRO = "#D4D2C8"      # contorno de botão; barras neutras
CORAL = "#D97757"       # despesas nos gráficos
AMBER = "#D4A14A"       # pendente, orçamento no limite
AMBER_BAR = "#A8761C"
AMBER_TEXT = "#8A6320"
RED = "#C94C4C"         # erro, estouro
RED_TEXT = "#B83C3C"

HANDLE = "@timtimcashcom"
SITE = "timtimcash.com"

# ---------------------------------------------------------------- marca (arquivos oficiais)
_MODULO = 44  # diâmetro da moeda, em unidades do desenho; os arquivos têm 1 módulo de margem

def _svg_oficial(nome, altura):
    """Carrega um SVG oficial de gerador/marca e recorta a margem de 1 módulo, deixando só a tinta."""
    import re
    txt = open(os.path.join(MARCA_DIR, nome), encoding="utf-8").read()
    txt = re.sub(r"<\?xml.*?\?>", "", txt, flags=re.S)
    txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
    txt = re.sub(r"<title>.*?</title>", "", txt, flags=re.S)
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', txt).group(1).split()]
    x, y, w, h = vb[0] + _MODULO, vb[1] + _MODULO, vb[2] - 2 * _MODULO, vb[3] - 2 * _MODULO
    largura = altura * w / h
    cab = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{largura:.1f}" height="{altura}" role="img" aria-label="timtimcash">'
    txt = re.sub(r"<svg[^>]*>", cab, txt, count=1)
    return txt.strip()

def logo(variant="color", size=64):
    """Símbolo oficial. variant: color (papel ou branco), white (negativo, sobre o verde), dark (fundo escuro)."""
    arq = {"color": "timtimcash-simbolo-cores-fundo-claro.svg", "white": "timtimcash-simbolo-negativo.svg",
           "dark": "timtimcash-simbolo-cores-fundo-escuro.svg"}[variant]
    return _svg_oficial(arq, size)

def logo_horizontal(variant="color", altura=44):
    arq = {"color": "timtimcash-logo-horizontal-cores-fundo-claro.svg", "white": "timtimcash-logo-horizontal-negativo.svg",
           "dark": "timtimcash-logo-horizontal-cores-fundo-escuro.svg"}[variant]
    return _svg_oficial(arq, altura)

def logo_vertical(variant="color", altura=160):
    arq = {"color": "timtimcash-logo-vertical-cores-fundo-claro.svg", "white": "timtimcash-logo-vertical-negativo.svg",
           "dark": "timtimcash-logo-vertical-cores-fundo-escuro.svg"}[variant]
    return _svg_oficial(arq, altura)

def wordmark(variant="color"):
    """Mantido por compatibilidade: o nome agora vem junto no logotipo horizontal oficial."""
    return ""

ARROW = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>'

# ---------------------------------------------------------------- CSS base
def font_faces():
    faces = []
    for w, f in [(400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]:
        faces.append(f"@font-face{{font-family:'Inter';font-weight:{w};src:url('file://{FONT_DIR}/Inter-{f}.ttf') format('truetype');}}")
    return "\n".join(faces)

# Regras do manual aplicadas aqui: títulos em 700 (800 só no nome, que vem do arquivo oficial),
# hierarquia por tamanho, peso e cor (nunca por transparência), sobretítulo 700 com +0,16 em,
# botões em pílula peso 600, fios #ECE9E0, sombras em duas camadas quase invisíveis.
CSS = f"""
{font_faces()}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}}
.slide{{position:relative;width:1080px;height:1350px;padding:84px 92px;display:flex;flex-direction:column}}
.light{{background:{BG};color:{INK}}}
.green{{background:{BRAND};color:#fff}}
.head{{display:flex;align-items:center;justify-content:space-between;height:64px}}
.brand{{display:flex;align-items:center}}
.count{{font-size:26px;font-weight:600;letter-spacing:.02em;color:{MUTED};font-variant-numeric:tabular-nums}}
.green .count{{color:#fff}}
.body{{flex:1;display:flex;flex-direction:column;justify-content:center}}
.foot{{display:flex;align-items:center;justify-content:space-between;height:40px;font-size:26px;font-weight:600;color:{MUTED}}}
.green .foot{{color:#fff}}
.swipe{{display:flex;align-items:center;gap:10px}}
.eyebrow{{font-size:26px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{BRAND_DARK};margin-bottom:34px}}
.green .eyebrow{{color:#fff}}
.h1,.h2,.h3,.lead,.p{{text-wrap:balance}}
.h1{{font-size:108px;line-height:1.0;font-weight:700;letter-spacing:-.048em}}
.h2{{font-size:84px;line-height:1.02;font-weight:700;letter-spacing:-.045em}}
.h3{{font-size:66px;line-height:1.06;font-weight:700;letter-spacing:-.04em}}
.lead{{font-size:46px;line-height:1.2;font-weight:500;letter-spacing:-.035em;margin-top:36px}}
.p{{font-size:40px;line-height:1.4;font-weight:400;color:{MUTED};margin-top:34px;letter-spacing:-.011em}}
.green .p,.green .lead{{color:#fff}}
.accent{{color:{BRAND}}}
.green .accent{{color:#fff}}
.visual{{margin-top:64px}}
.pill{{display:inline-flex;align-items:center;gap:14px;background:#fff;color:{BRAND_DARK};font-weight:600;font-size:38px;padding:24px 40px;border-radius:999px;letter-spacing:-.01em}}
.light .pill{{background:{BRAND};color:#fff}}
.chip{{display:inline-flex;align-items:center;height:76px;padding:0 34px;border-radius:999px;background:#fff;border:2px solid {FIO};font-size:34px;font-weight:600;color:{INK}}}
.card{{background:#fff;border-radius:28px;box-shadow:0 1px 2px rgba(15,20,16,.04),0 14px 34px -16px rgba(15,20,16,.14);border:1px solid {FIO}}}
.sk{{height:18px;border-radius:9px;background:{FIO}}}
.azulejo{{display:flex;align-items:center;justify-content:center;background:{SOFT};color:{BRAND_DARK};border-radius:28%}}
.num{{font-variant-numeric:tabular-nums}}
.head,.body,.foot{{position:relative;z-index:1}}
/* ---- moldura de 24/12/2026: título sempre no mesmo lugar, visual que ocupa o resto, progresso no alto ---- */
.slide.m3{{padding:60px 92px 52px}}
.m3 .prog{{display:flex;gap:10px;height:8px;flex:none}}
.m3 .prog i{{flex:1;border-radius:4px;background:#E4E1D6}}
.m3 .prog i.on{{background:{BRAND}}}
.m3.green .prog i{{background:{BRAND_DARK}}}
.m3.green .prog i.on{{background:#fff}}
.m3.miolo .head{{height:44px;margin-top:30px;flex:none}}
.m3.miolo .sobre .eyebrow{{margin:0;white-space:nowrap}}
.m3 .body{{justify-content:flex-start;min-height:0}}
.m3.miolo .body{{padding-top:34px}}
.m3.miolo .body.livre{{justify-content:center;padding-top:0}}
.m3 .h1,.m3 .h2,.m3 .h3{{letter-spacing:-.047em}}
.m3.miolo .p{{margin-top:22px!important;font-size:37px!important;line-height:1.36}}
.m3 .resto{{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;justify-content:center}}
.m3.miolo .resto{{margin:34px 0 26px}}
.m3 .resto .visual{{margin-top:0!important}}
.m3.miolo .palco{{background:{SOFT};border-radius:44px;margin:32px -44px 24px;padding:36px 44px 26px;align-items:center}}
.m3 .palco .nota{{color:{BRAND_DEEP}}}
.m3 .palco .conteudo{{width:100%}}
.m3 .foot{{height:44px;flex:none}}
.m3.capa{{padding:74px 92px 58px}}
.m3.capa .head{{height:52px;flex:none}}
.m3.capa .body{{padding-top:62px}}
.m3.capa .body.livre{{padding-top:30px;justify-content:center}}
.m3.capa .eyebrow{{margin-bottom:26px}}
.m3.capa .resto{{margin:44px 0 34px}}
.m3.capa .foot{{height:76px}}
.vai{{width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:{INK};color:#fff}}
.dark .vai{{background:{MENTA};color:{INK}}}
.soft .vai{{background:{BRAND_DEEP};color:#fff}}
.green .vai{{background:#fff;color:{BRAND_DARK}}}
.m3.fecho .head{{height:60px;margin-top:38px;flex:none}}
.fim-t{{font-size:104px;line-height:1.0;font-weight:700;letter-spacing:-.05em;text-wrap:balance}}
.fim-l{{font-size:44px;line-height:1.28;font-weight:500;letter-spacing:-.03em;margin-top:34px;text-wrap:balance}}
.m3.fecho .body{{justify-content:center;padding-bottom:12px}}
.m3.fecho .pill{{margin-top:52px;align-self:flex-start}}
.acoes{{display:flex;background:{BRAND_DARK};border-radius:40px;margin:0 -36px 34px;padding:34px 14px;flex:none;position:relative;z-index:1}}
.acoes>div{{flex:1;padding:0 30px;border-left:2px solid rgba(255,255,255,.22)}}
.acoes>div:first-child{{border-left:0}}
.acoes b{{display:block;font-size:36px;font-weight:700;letter-spacing:-.03em;margin-top:16px}}
.acoes span{{display:block;font-size:27px;font-weight:500;line-height:1.25;margin-top:6px;letter-spacing:-.015em;text-wrap:balance}}
.bigwater{{position:absolute;z-index:0;right:-30px;bottom:-300px;font-size:760px;font-weight:700;letter-spacing:-.06em;line-height:1;color:{BRAND_DARK};pointer-events:none}}
"""

# Ajuste no navegador: o sobretítulo do slide vai para o alto, o título ganha o maior corpo que cabe em 2 linhas (3 na capa) e o
# que vem depois dele cresce até ocupar o espaço que sobra. A tela real entra num palco verde suave, da largura do slide.
AJUSTE = r"""
(function(){
  const S = document.querySelector('.slide.m3'); if (!S) { window.__pronto = true; return; }
  if (S.classList.contains('fecho')) { document.fonts.load('700 80px Inter').then(() => document.fonts.ready).then(() => {
    const T = document.querySelector('.fim-t'), r = document.createRange(); r.selectNodeContents(T);
    const f = T.querySelectorAll('br').length + 1, n = () => Math.round(T.getBoundingClientRect().height / parseFloat(T.style.fontSize));
    let ok = false;
    if (f > 1) for (const tam of [112, 108, 104, 100, 96, 92, 88, 84, 80, 76]) { T.style.fontSize = tam + 'px'; if (n() === f && T.scrollWidth <= T.clientWidth + 1) { ok = true; break; } }
    if (!ok) for (const tam of [112, 104, 98, 92, 86, 80, 74]) { T.style.fontSize = tam + 'px'; if (n() <= (tam > 98 ? 2 : 3) && T.scrollWidth <= T.clientWidth + 1) break; }
    window.__pronto = true; }); return; }
  const capa = S.classList.contains('capa'), B = S.querySelector('.body');
  const linhas = e => { const r = document.createRange(); r.selectNodeContents(e); const ys = [];
    for (const q of r.getClientRects()) if (q.width > 1 && !ys.some(y => Math.abs(y - q.bottom) < q.height * .5)) ys.push(q.bottom); return ys.length; };
  function ajusta(){
    const eb = B.querySelector('.eyebrow');
    if (!capa && eb) S.querySelector('.sobre').appendChild(eb);
    const filhos = [...B.children].filter(e => e.tagName !== 'STYLE');
    const ti = filhos.findIndex(e => e.matches('.h1,.h2,.h3') || e.querySelector('.h1,.h2,.h3'));
    if (ti < 0 || filhos[ti].querySelector('img,.card') ) { B.classList.add('livre'); window.__info = {livre: true}; window.__pronto = true; return; }
    let k = ti + 1; while (k < filhos.length && filhos[k].matches('.p')) k++;
    const resto = document.createElement('div'); resto.className = 'resto';
    const cont = document.createElement('div'); cont.className = 'conteudo'; resto.appendChild(cont);
    filhos.slice(k).forEach(e => cont.appendChild(e)); B.appendChild(resto);
    if (!capa && cont.querySelector('img')) resto.classList.add('palco');
    // título
    const T = filhos[ti].matches('.h1,.h2,.h3') ? filhos[ti] : filhos[ti].querySelector('.h1,.h2,.h3');
    const fixo = S.dataset.titulo ? [parseFloat(S.dataset.titulo)] : null;
    const tams = fixo || (capa ? [132, 126, 120, 114, 108, 102, 96, 90] : [84, 80, 76, 72, 68, 64, 60]);
    const palco = resto.classList.contains('palco'); let feito = false;
    if (palco && !fixo) for (const tam of [84, 80, 76, 72, 68]) { T.style.fontSize = tam + 'px'; T.style.lineHeight = 1.04;       // com tela real, título de 1 linha
      if (linhas(T) === 1 && T.scrollWidth <= T.clientWidth + 1) { feito = true; break; } }
    if (capa && !fixo && T.querySelectorAll('br').length === 1) for (const tam of [120, 114, 108, 102, 98, 94]) { T.style.fontSize = tam + 'px'; T.style.lineHeight = .99;      // duas frases, duas linhas
      if (linhas(T) === 2 && T.scrollWidth <= T.clientWidth + 1) { feito = true; break; } }
    if (!feito) for (const tam of tams) { T.style.fontSize = tam + 'px'; T.style.lineHeight = capa ? .99 : 1.04;
      const n = linhas(T), cabe = T.scrollWidth <= T.clientWidth + 1;
      if (cabe && (n <= 2 || (capa && n <= 3 && tam <= 114) || (capa && n > 3 && tam <= 96) || (!capa && tam <= 60))) break; }
    // o que vem depois: zoom até ocupar a altura livre, sem passar da largura
    const zmax = parseFloat(S.dataset.zmax || (cont.querySelector('img') ? 1.5 : 1.3));
    const lim = resto.getBoundingClientRect(), cs = getComputedStyle(resto);
    const altura = lim.height - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
    const x0 = resto.classList.contains('palco') ? lim.left + 24 : 64, x1 = 1080 - x0;
    const els = [...cont.querySelectorAll('*')].filter(e => !e.closest('svg') || e.tagName === 'svg').filter(e => !(e.tagName === 'IMG' && getComputedStyle(e.parentElement).overflow === 'hidden'));
    cont.style.zoom = 1; const larg = cont.getBoundingClientRect().width;
    const base = els.map(e => ({e, sobra: e.scrollWidth - e.clientWidth}));
    // textos de colunas estreitas não podem ganhar linhas; os largos podem
    const estreitos = els.filter(e => e.tagName !== 'svg' && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())
      && e.getBoundingClientRect().width < larg * .46).map(e => ({e, n: linhas(e)})).map(b => ({e: b.e, n: b.n >= 3 ? b.n + 2 : b.n}));
    // linhas com itens lado a lado: a folga entre os itens não some, e uma grade que quebra em linhas não muda de número de colunas
    const flex = els.filter(e => e.tagName !== 'svg' && /flex|grid/.test(getComputedStyle(e).display) && e.children.length > 1);
    const vao = e => { let m = 1e9; const c = [...e.children].map(q => { const g = document.createRange(); g.selectNodeContents(q); const a = q.getBoundingClientRect(), b = g.getBoundingClientRect();
        const cru = getComputedStyle(q).backgroundColor === 'rgba(0, 0, 0, 0)' && q.tagName !== 'svg' && b.width; return cru ? {top: a.top, bottom: a.bottom, left: b.left, right: b.right} : a; });
      for (let i = 1; i < c.length; i++) if (c[i].left > c[i-1].left && c[i].top < c[i-1].bottom && c[i-1].top < c[i].bottom) m = Math.min(m, c[i].left - c[i-1].right); return m; };
    const fileiras = e => new Set([...e.children].map(q => Math.round(q.getBoundingClientRect().top))).size;
    const sobraDir = e => { const r = e.getBoundingClientRect(); let m = -1e9; for (const q of e.querySelectorAll('*')) { if (q.closest('svg') && q.tagName !== 'svg') continue; if (!q.children.length && q.textContent.trim()) { const g = document.createRange(); g.selectNodeContents(q); m = Math.max(m, g.getBoundingClientRect().right); } } return r.right - m; };
    const cartoes = els.filter(e => e.matches('.card,.sombra') || parseFloat(getComputedStyle(e).borderTopLeftRadius) >= 20 && getComputedStyle(e).backgroundColor !== 'rgba(0, 0, 0, 0)').map(e => ({e, v: sobraDir(e)})).filter(b => b.v > 6 && b.v < 1e8);
    const vaos = flex.map(e => ({e, v: vao(e), f: e.children.length >= 12 ? fileiras(e) : 0}));
    cont.style.zoom = 1; const h1 = cont.getBoundingClientRect().height;
    const fora1 = els.some(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > x1 + 1 || r.left < x0 - 1); });
    const bom = z => { cont.style.zoom = z; if (cont.getBoundingClientRect().height > altura) return false;
      if (!fora1) for (const e of els) { const r = e.getBoundingClientRect(); if (r.width && (r.right > x1 + 1 || r.left < x0 - 1)) return false; }
      for (const b of base) if (b.sobra <= 0 && b.e.clientWidth > 0 && b.e.scrollWidth - b.e.clientWidth > 1) return false;
      for (const b of estreitos) if (linhas(b.e) > b.n) return false;
      for (const b of cartoes) if (sobraDir(b.e) / z < Math.min(b.v, 22) - 1) return false;
      for (const b of vaos) { if (b.v < 1e8 && vao(b.e) < Math.min(b.v - 1, 18)) return false; if (b.f && fileiras(b.e) !== b.f) return false; }
      return true; };
    if (capa) {      // na capa o desenho não se rearranja: só aumenta inteiro, a partir da esquerda ou do centro
      cont.style.width = '896px'; let l = 1e9, r = -1e9; for (const e of els) { const q = e.getBoundingClientRect(); if (q.width && getComputedStyle(e).visibility !== 'hidden') { l = Math.min(l, q.left); r = Math.max(r, q.right); } }
      const meio = (l + r) / 2 - 92, h = cont.getBoundingClientRect().height, esq = l < 100 && r < 900;
      let z = Math.min(zmax, altura / h, (1080 - 2 * 76) / (r - l)); if (esq) z = Math.min(zmax, altura / h, (1004 - l) / (r - l)); z = Math.max(.6, z);
      cont.style.zoom = z; cont.style.marginLeft = (esq ? 0 : (448 - meio * z) / z) + 'px';
      window.__info = {z: +z.toFixed(2), titulo: T.style.fontSize, linhas: linhas(T), usa: +(cont.getBoundingClientRect().height / altura).toFixed(2)};
      window.__pronto = true; return; }
    let z = 1; if (fora1 && h1 <= altura) z = 1; else { z = .7; for (let q = .7; q <= zmax + .001; q += .01) if (bom(q)) z = q; }
    cont.style.zoom = z;
    // sobrou altura: os cartões ganham respiro por dentro, em vez de um vazio em volta
    const h2 = cont.getBoundingClientRect().height;
    if (h2 < altura * .86 && !resto.classList.contains('palco')) {
      const cor = e => getComputedStyle(e).backgroundColor !== 'rgba(0, 0, 0, 0)' && parseFloat(getComputedStyle(e).borderTopLeftRadius) >= 14 && e.getBoundingClientRect().height > 105 && e.getBoundingClientRect().width > 150;
      const blocos = els.filter(e => e.tagName !== 'svg' && getComputedStyle(e).position === 'static' && cor(e) && !els.some(p => p !== e && p.contains(e) && cor(p)));
      const tops = new Set(blocos.map(e => Math.round(e.getBoundingClientRect().top)));
      const guarda = blocos.map(e => e.style.cssText), largs = blocos.map(e => e.getBoundingClientRect().width), alt0 = blocos.map(e => e.getBoundingClientRect().height);
      const volta = () => blocos.forEach((e, i) => { e.style.cssText = guarda[i]; });
      if (blocos.length) for (let p = Math.min(40, (altura * .9 - h2) / (2 * tops.size)) / z; p > 5; p *= .6) {
        blocos.forEach((e, i) => { const c = getComputedStyle(e), pt = parseFloat(c.paddingTop), pb = parseFloat(c.paddingBottom);
          if (!pt && e.children.length > 1 && c.display === 'block') return;
          if (!pt) { e.style.minHeight = (alt0[i] / z + 2 * p) + 'px'; if (c.display === 'block') { e.style.display = 'flex'; e.style.flexDirection = 'column'; e.style.justifyContent = 'center'; } return; }
          e.style.paddingTop = (pt + p) + 'px'; e.style.paddingBottom = (pb + p) + 'px'; if (e.style.height) e.style.height = 'auto'; });
        for (const e of blocos) { const pai = e.parentElement, c = getComputedStyle(pai); if (c.display !== 'flex' || c.flexDirection !== 'row') continue;      // cartões lado a lado: mesma altura
          const irm = blocos.filter(q => q.parentElement === pai); if (irm.length < 2) continue; const h = Math.max(...irm.map(q => q.getBoundingClientRect().height)); irm.forEach(q => { q.style.minHeight = (h / z) + 'px'; }); }
        const ok = cont.getBoundingClientRect().height <= altura * .97 && blocos.every((e, i) => Math.abs(e.getBoundingClientRect().width - largs[i]) < 2 && e.getBoundingClientRect().height < alt0[i] + 4 * p * z + 60)
          && els.every(e => { const r = e.getBoundingClientRect(); return fora1 || !r.width || (r.right <= x1 + 1 && r.left >= x0 - 1); });
        if (ok) break; volta(); } }
    window.__info = {z: +z.toFixed(2), titulo: T.style.fontSize, linhas: linhas(T), usa: +(cont.getBoundingClientRect().height / altura).toFixed(2)};
    window.__pronto = true;
  }
  document.fonts.load('700 80px Inter').then(() => document.fonts.ready).then(() => {
    const im = [...document.images].filter(i => !i.complete); Promise.all(im.map(i => new Promise(r => { i.onload = i.onerror = r; }))).then(ajusta); });
})();
"""

def page(inner, theme="light", dados=""):
    return f"<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='slide {theme}'{dados}>{inner}</div><script>{AJUSTE}</script></body></html>"

def progresso(idx, total):
    return "<div class='prog'>" + "".join(f"<i class='{'on' if i < idx else ''}'></i>" for i in range(total)) + "</div>"

def header(theme, idx=None, total=None):
    v = "color" if theme == "light" else "white"
    return f"<div class='head'><div class='brand'>{logo_horizontal(v, 44)}</div></div>"

def footer(last=False, single=False):
    if single or last:
        right = f"<span>{SITE}</span>"
    else:
        right = f"<span class='swipe'>Arraste {ARROW}</span>"
    return f"<div class='foot'><span>{HANDLE}</span>{right}</div>"

def slide(theme, body, idx=None, total=None, single=False, extra="", dados=""):
    """Slide de dentro. Moldura de 24/12/2026: progresso no alto, sobretítulo e símbolo na mesma linha, título fixo."""
    if single or not idx:
        return page(extra + header(theme) + f"<div class='body' style='justify-content:center'>{body}</div>" + footer(single=True), theme)
    simbolo = logo("color" if theme == "light" else "white" if theme == "green" else "dark", 34)
    head = f"{progresso(idx, total)}<div class='head'><div class='sobre'></div><div class='brand'>{simbolo}</div></div>"
    return page(extra + head + f"<div class='body'>{body}</div>" + footer(last=idx == total), theme + " m3 miolo", dados)

# ---------------------------------------------------------------- visuais
def v_month_bar():
    return f"""<div class='visual'>
  <div style='position:relative;height:26px;border-radius:13px;background:{FIO};overflow:hidden'>
    <div style='position:absolute;left:0;top:0;bottom:0;width:63%;background:{BRAND};border-radius:13px'></div>
  </div>
  <div style='position:relative;margin-top:22px;height:40px;font-size:28px;font-weight:600;color:{MUTED}'>
    <span style='position:absolute;left:0'>dia 1</span>
    <span style='position:absolute;left:63%;transform:translateX(-50%);color:{BRAND_DARK}'>acabou</span>
    <span style='position:absolute;right:0'>dia 30</span>
  </div>
</div>"""

def v_fatura():
    return f"""<div class='visual'><div class='card' style='padding:44px 48px;display:flex;align-items:center;justify-content:space-between'>
  <div>
    <div style='font-size:28px;font-weight:600;color:{MUTED}'>Total da fatura</div>
    <div style='font-size:76px;font-weight:700;letter-spacing:-.03em;margin-top:8px'>R$ <span class='accent'>?</span></div>
  </div>
  <svg width="150" height="100" viewBox="0 0 150 100" fill="none"><rect x="1" y="1" width="148" height="98" rx="14" fill="{SOFT}" stroke="{BRAND}" stroke-width="2"/><rect x="18" y="26" width="34" height="26" rx="5" fill="{MENTA}"/><rect x="18" y="70" width="80" height="8" rx="4" fill="{MENTA_CLARA}"/></svg>
</div></div>"""

def v_chips():
    seg = ["#059669", "#10b981", "#6ee7b7"]
    chips = "".join(f"<span class='chip'><span style='width:18px;height:18px;border-radius:50%;background:{c};margin-right:16px'></span>{t}</span>" for t, c in zip(["Café", "Delivery", "Assinatura"], seg))
    return f"""<div class='visual'>
  <div style='display:flex;gap:18px;flex-wrap:wrap'>{chips}</div>
  <div style='display:flex;height:26px;border-radius:13px;overflow:hidden;margin-top:40px;gap:4px'>
    <div style='flex:3;background:{seg[0]}'></div><div style='flex:4;background:{seg[1]}'></div><div style='flex:2;background:{seg[2]}'></div>
  </div>
</div>"""

def v_grid30():
    cols = ["#059669", "#10b981", "#34d399", "#6ee7b7", "#a7f3d0"]
    cells = []
    for i in range(30):
        c = cols[(i * 7 + i // 3) % len(cols)]
        cells.append(f"<div style='height:56px;border-radius:14px;background:{c}'></div>")
    return f"""<div class='visual'>
  <div style='display:grid;grid-template-columns:repeat(10,1fr);gap:12px'>{''.join(cells)}</div>
  <div style='margin-top:22px;font-size:28px;font-weight:600;color:{MUTED}'>30 dias</div>
</div>"""

def v_cta_pill():
    return f"<div class='visual' style='display:flex;align-items:center;gap:30px'><span class='pill'>Link na bio {ARROW}</span></div>"

def v_fx_cover():
    return f"""<div class='visual' style='display:flex;align-items:center;gap:22px'>
  <span class='pill' style='padding:20px 36px'>R$</span>
  <span style='color:#fff'>{ARROW.replace('width="30" height="30"','width="44" height="44"')}</span>
  <span class='pill' style='padding:20px 36px'>US$</span>
</div>"""

def v_fx_line():
    # linha de câmbio com remessas em datas diferentes (sem valores)
    path = "M0 150 C 60 120, 110 60, 170 90 S 280 170, 340 120 S 450 30, 520 70 S 640 160, 700 110 S 820 40, 896 60"
    pts = [(170, 90), (340, 120), (520, 70), (760, 78)]
    dots = "".join(f"<line x1='{x}' y1='{y}' x2='{x}' y2='210' stroke='{MENTA}' stroke-width='2' stroke-dasharray='5 7'/><circle cx='{x}' cy='{y}' r='14' fill='{BRAND}' stroke='#fff' stroke-width='5'/>" for x, y in pts)
    return f"""<div class='visual'><div class='card' style='padding:40px 40px 30px'>
  <svg width="100%" viewBox="0 0 896 230" fill="none">
    <line x1="0" y1="210" x2="896" y2="210" stroke="{FIO}" stroke-width="2"/>
    <path d="{path}" stroke="{MUTED}" stroke-width="5" stroke-linecap="round" fill="none"/>
    {dots}
  </svg>
  <div style='display:flex;justify-content:space-between;margin-top:14px;font-size:26px;font-weight:600;color:{MUTED}'>
    <span>câmbio</span><span style='display:flex;align-items:center;gap:10px'><span style='width:16px;height:16px;border-radius:50%;background:{BRAND}'></span>remessas</span>
  </div>
</div></div>"""

def v_rows():
    def row(icon, label, w1, w2, strong=False):
        return f"""<div style='display:flex;align-items:center;gap:26px;padding:22px 0;border-bottom:{'none' if strong else '1px solid ' + FIO}'>
  <div style='width:64px;height:64px;border-radius:18px;background:{SOFT};display:flex;align-items:center;justify-content:center;color:{BRAND_DARK}'>{icon}</div>
  <div style='flex:1'><div style='font-size:32px;font-weight:{700 if strong else 600}'>{label}</div><div class='sk' style='width:{w1}px;margin-top:14px'></div></div>
  <div class='sk' style='width:{w2}px;height:24px'></div>
</div>"""
    up = '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7"/><path d="M8 7h9v9"/></svg>'
    flag = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/></svg>'
    rows = row(up, "Remessa", 180, 150) + row(up, "Remessa", 150, 170) + row(flag, "Saldo de fechamento", 170, 190, True)
    return f"<div class='visual'><div class='card' style='padding:10px 44px'>{rows}</div></div>"

def v_years():
    bars = [("2022", 46), ("2023", 70), ("2024", 58), ("2025", 88), ("2026", 64)]
    cols = "".join(f"""<div style='flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:16px'>
  <div style='width:100%;height:{h*2.4:.0f}px;border-radius:16px 16px 6px 6px;background:{BRAND if i==3 else MENTA_CLARA}'></div>
  <div style='font-size:28px;font-weight:600;color:{MUTED};font-variant-numeric:tabular-nums'>{y}</div></div>""" for i, (y, h) in enumerate(bars))
    return f"<div class='visual'><div class='card' style='padding:44px 44px 34px'><div style='display:flex;gap:26px;height:270px;align-items:flex-end'>{cols}</div></div></div>"

def v_ptax():
    return f"""<div class='visual'>
  <div style='display:flex;gap:24px'>
    <div class='card' style='flex:1;padding:40px 44px'><div style='font-size:28px;font-weight:600;color:{MUTED}'>em dólar</div><div style='font-size:88px;font-weight:700;letter-spacing:-.04em;margin-top:6px'>US$</div></div>
    <div class='card' style='flex:1;padding:40px 44px'><div style='font-size:28px;font-weight:600;color:{MUTED}'>em real</div><div style='font-size:88px;font-weight:700;letter-spacing:-.04em;margin-top:6px'>R$</div></div>
  </div>
  <div style='display:inline-flex;align-items:center;gap:14px;margin-top:28px;background:{SOFT};color:{BRAND_DEEP};font-size:30px;font-weight:700;padding:18px 30px;border-radius:999px'>
    <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>
    PTAX · Banco Central
  </div>
</div>"""
