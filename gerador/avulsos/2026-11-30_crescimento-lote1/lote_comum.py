# -*- coding: utf-8 -*-
"""Peças comuns do primeiro lote de crescimento orgânico (30/11/2026): 3 ideias de Reel, cada uma com 2 aberturas
(A: pergunta; B: afirmação com número), para sair como Trial Reel. Mesmo kit dos Reels aprovados (reelkit.py) e a mesma
mesa de som das trilhas originais de 20/11 (som.py). Roteiros e peças do lote, publicados no repositório depois de aprovados pelo dono.
"""
import os, sys, subprocess
import numpy as np

LOTE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/timtimcash-social/gerador/semanas/2026-11/kit")
sys.path.insert(0, "/home/claude/timtimcash-social/gerador/avulsos/2026-11-21_dois-videos")
import reelkit as K          # noqa: E402
import som as S              # noqa: E402
A = K.A
SAIDA = os.path.join(LOTE, "saida")
TRAB = os.path.join(LOTE, "trabalho")
MENOS = "−"

CSS_COMUM = f"""
#gk{{z-index:5}}
.gk-eb{{position:absolute;left:90px;top:700px;font-size:34px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{A.MENTA}}}
.gk-t{{position:absolute;left:90px;top:762px;width:860px;font-size:128px;line-height:.98;font-weight:700;letter-spacing:-.05em;color:#fff;
  text-wrap:balance;transform-origin:0 50%}}
.gk-t b{{color:{A.MENTA};font-weight:700}}
.eb{{position:absolute;left:90px;top:300px;font-size:30px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{A.BRAND_DARK};opacity:0}}
.tt{{position:absolute;left:90px;top:352px;width:880px;font-size:84px;line-height:1.02;font-weight:700;letter-spacing:-.045em;text-wrap:balance;opacity:0}}
.tt b{{color:{A.BRAND_DARK}}}
.rot{{font-size:36px;font-weight:600;color:{A.MUTED};letter-spacing:-.01em}}
.num{{font-variant-numeric:tabular-nums;font-feature-settings:'tnum','cv11','ss01'}}
.ex{{position:absolute;left:90px;width:880px;top:1545px;font-size:30px;font-weight:500;color:{A.MUTED};opacity:0}}
#tk{{z-index:4;visibility:hidden}}
.tk-t{{position:absolute;left:90px;top:700px;width:880px;font-size:120px;line-height:1.0;font-weight:700;letter-spacing:-.05em;text-wrap:balance}}
.tk-t b{{color:{A.BRAND_DEEP}}}
.tk-n{{position:absolute;left:90px;top:1250px;width:860px;font-size:34px;font-weight:500;color:{A.BRAND_DEEP};letter-spacing:-.01em}}
#fim{{z-index:6}}
"""

JS_COMUM = r"""
function vis(id, t, a, b){ $(id).style.visibility = (t >= a && (b === undefined || t < b)) ? 'visible' : 'hidden'; }
function entra(id, t, a, b, dy){ dy = dy===undefined ? 30 : dy; const e=$(id); const vin=pout(t,a,a+.28), vout=b ? prog(t,b,b+.22) : 0;
  e.style.opacity=Math.min(vin, 1-vout); e.style.transform=`translateY(${(1-vin)*dy - vout*dy*.6}px)`; }
function pop(id, t, a, b){ const e=$(id); const p=pback(t,a,a+.36), vout=b ? prog(t,b,b+.2) : 0;
  e.style.opacity=Math.min(lin(t,a,a+.1), 1-vout); e.style.transform=`scale(${.7+.3*p})`; }
// gancho: legível desde o primeiro quadro, com um avanço lento (o vídeo já começa em movimento)
function gancho(t, fimG){ vis('gk', t, 0, fimG); const p = lin(t, 0, fimG); $('gkt').style.transform = `scale(${1 + .045*p})`;
  $('gkeb').style.transform = `translateY(${-10*p}px)`; }
"""


def gancho(eyebrow, texto):
    """Cena de abertura em tinta: sobretítulo e a frase do gancho, inteira no primeiro quadro."""
    return f"""<div class="cena tinta" id="gk">
  <div class="gk-eb" id="gkeb">{eyebrow}</div>
  <div class="gk-t" id="gkt">{texto}</div>
</div>"""


def pagina(corpo, css, js):
    return K.pagina(corpo, CSS_COMUM + css, JS_COMUM + js)


def capa(corpo, fundo):
    return K.pagina_capa(corpo, CSS_COMUM, fundo=fundo)


# ---------------------------------------------------------------- trilha original (feita em código, como as de 20/11)
def trilha(dur, corte, eventos, fim, semente, caminho, notas_evento=None):
    """Gancho (0 a `corte`): acorde em Lá menor e tiques que sobem até o corte. Depois, 112 batidas por minuto em Dó, Sol,
    Lá menor e Fá, com marimba, baixo, bumbo, palmas e chimbal; um sopro antes de cada troca de cena (`eventos`) e um
    sino em cada número que aparece (`notas_evento`: lista de (tempo, nota MIDI)). Fechamento em Dó e o brinde."""
    m = S.Mesa(dur, semente); rng = m.rng; mi = S.midi
    m.toca(S.pad(rng, [45, 52, 57, 60, 64], corte + .1, ataque=.04, solta=.25, corte=1300), 0, g=.48, sala=.4, via="base")
    m.toca(S.sub(mi(33), corte), 0, g=.24, via="base")
    esc = [69, 72, 74, 76, 79, 81, 84, 86]
    for i, n in enumerate(esc):
        s = .05 + (corte - .2) * (1 - (1 - (i + 1) / len(esc)) ** .5)
        m.toca(S.marimba(mi(n), .22, .06), s, pan=-.4 + i * .11, g=.1 + .008 * i, sala=.5)
    m.toca(S.baque(66), corte, g=.42)
    bpm = 112; bt = 60 / bpm
    acordes = [([48, 55, 60, 64], 36), ([43, 50, 55, 59], 31), ([45, 52, 57, 60], 33), ([41, 48, 53, 57], 29)]
    arpejo = [0, 2, 1, 3, 2, 1, 3, 2]
    t, k = corte, 0
    while t < fim - .05:
        notas, bx = acordes[k % 4]; compasso = min(4 * bt, fim - t)
        m.toca(S.pad(rng, notas, compasso, ataque=.08, solta=.25, corte=1500), t, g=.34, sala=.45, via="base")
        m.toca(S.baixo(mi(bx), min(2 * bt, compasso)), t, g=.32, via="base")
        if compasso > 2 * bt: m.toca(S.baixo(mi(bx + 7), 2 * bt), t + 2 * bt, g=.26, via="base")
        for j in range(8):
            s = t + j * bt / 2
            if s >= fim - .05: break
            m.toca(S.marimba(mi(notas[arpejo[j]] + 24), .32, .1), s, pan=-.35 if j % 2 else .35, g=.12, sala=.45)
            m.toca(S.chimbal(rng), s, pan=.25, g=.045 if j % 2 else .065)
            if j % 2 == 0:
                m.toca(S.bumbo(rng, 46, .2), s, g=.34); m.abre(s, .4, .09, .22)
            if j in (2, 6):
                m.toca(S.palmas(rng), s, pan=-.1, g=.13, sala=.5)
        t += 4 * bt; k += 1
    for e in eventos:
        m.toca(S.sopro(rng, .4, 500, 6200, crescendo=True), e - .38, g=.16, sala=.3)
    for s, n in (notas_evento or []):
        m.toca(S.sino(mi(n), .9, 1.0, .35), s, pan=.15, g=.13, sala=.8, eco=.35)
    resto = dur - fim
    m.toca(S.pad(rng, [48, 55, 60, 62, 64, 67], resto, ataque=.05, solta=.5), fim, g=.46, sala=.5, via="base")
    for n in [60, 64, 67, 74]:
        m.toca(S.epiano(mi(n), resto, min(1.6, resto)), fim, g=.18, sala=.6)
    m.toca(S.bumbo(rng, 44, .26), fim, g=.44); m.abre(fim, .5, .14, .4)
    for i, n in enumerate([72, 76, 79, 84]):
        m.toca(S.marimba(mi(n), .9, .3), fim + .35 + .18 * i, pan=-.3 if i % 2 else .3, g=.16, sala=.8, eco=.35)
    S.tim_tim(m, [fim + 1.15, fim + 1.28], mi(88), mi(91), g=.26)
    m.fecha(caminho, saida=.55)
    return caminho


def juntar(pasta, wav, dur):
    """Põe a trilha no vídeo mudo (o vídeo não é recodificado) e refaz a prévia leve, sem som, para a página."""
    video = os.path.join(pasta, "reel.mp4"); tmp = os.path.join(pasta, "reel_som.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{dur:.3f}", "-movflags", "+faststart",
                    "-use_editlist", "0", tmp], check=True)
    os.replace(tmp, video)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-vf", "scale=720:1280", "-c:v", "libx264", "-crf", "28",
                    "-preset", "veryfast", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", os.path.join(pasta, "previa.mp4")], check=True)


def rodar(nome, var, html, dur, capa_html, corte, eventos, fim, notas_evento, semente):
    pasta = os.path.join(SAIDA, f"{nome}_{var}")
    trab = os.path.join(TRAB, f"{nome}_{var}")
    K.executar(html, dur, pasta, trab, capa_html=capa_html)
    if os.environ.get("REEL_PREVIA"):
        return
    wav = trilha(dur, corte, eventos, fim, semente, os.path.join(trab, "trilha.wav"), notas_evento)
    juntar(pasta, wav, dur)
    print("pronto", pasta)
