# -*- coding: utf-8 -*-
"""Trilha original nos 20 Reels de janeiro e fevereiro de 2027 (02/12/2026). Eles eram mudos (faixa de áudio em silêncio).
O vídeo não muda: a imagem é copiada como está e só o áudio é trocado. Estes Reels já abrem com a pergunta grande no
primeiro quadro, então não levam o cartão de gancho que os de dezembro levaram.

Como a trilha acompanha o vídeo:
- as trocas de cena são achadas no próprio vídeo (diferença entre quadros a 10 por segundo, picos com pelo menos 1,7 s
  entre eles); cada troca ganha um sopro antes e um sino depois;
- o fechamento verde (FIM) vem do roteiro de cada Reel (`FIM = ...` em gerador/semanas/<mês>/equipes/*/reel_NN.py);
- cada Reel tem o seu tom e o seu andamento (TONS e BPMS), para os 20 não soarem iguais; a marca sonora do fim
  (o brinde, tim-tim) é a mesma em todos. Volume em -14 LUFS, como nos outros.

python3 reels_janfev_som.py            # os 20
python3 reels_janfev_som.py 01-13      # só o de 13/01 (use depois de refazer um vídeo)
Saída: saida_som/<pasta>/reel.mp4 (copiar para posts/<pasta>/reel.mp4)."""
import os, re, sys, glob, subprocess
import numpy as np
from lote_comum import S, LOTE

RAIZ = os.environ.get("REPO", os.path.abspath(os.path.join(LOTE, "..", "..", "..")))
SAI = os.path.join(LOTE, "saida_som")
TRAB = os.path.join(LOTE, "trabalho_som")
TONS = [0, 2, -2, 3, -3, 5, -5, 1, -1, 4]            # semitons acima ou abaixo de Dó
BPMS = [112, 108, 116, 104, 118]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())


def fim_do_roteiro(pasta):
    mes, dia = pasta[:7], pasta[8:10]
    for f in glob.glob(os.path.join(RAIZ, "gerador", "semanas", mes, "equipes", "*", f"reel_{dia}.py")):
        ns = {}
        for linha in open(f, encoding="utf-8"):
            m = re.match(r"^(FIM|DUR)\s*=\s*(.+?)\s*(#.*)?$", linha)
            if m:
                try: ns[m.group(1)] = float(eval(m.group(2), {"round": round}, ns))
                except Exception: pass
        if "FIM" in ns: return ns["FIM"]
    return None


def trocas_de_cena(video, fim):
    """Tempos (s) em que a imagem muda de uma vez: picos da diferença entre quadros, a 10 quadros por segundo."""
    w, h, fps = 54, 96, 10
    bruto = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", video, "-vf", f"fps={fps},scale={w}:{h},format=gray",
                            "-f", "rawvideo", "-"], capture_output=True).stdout
    q = np.frombuffer(bruto, np.uint8).reshape(-1, h, w).astype(np.float32)
    d = np.abs(np.diff(q, axis=0)).mean(axis=(1, 2))
    t = (np.arange(len(d)) + 1) / fps
    limiar = max(6.0, float(np.percentile(d, 90)))
    cand = sorted(((d[i], t[i]) for i in range(len(d)) if d[i] >= limiar and 1.6 <= t[i] <= fim - 1.2), reverse=True)
    escolhidos = []
    for _, tt in cand:
        if all(abs(tt - e) >= 1.7 for e in escolhidos): escolhidos.append(float(tt))
    return sorted(escolhidos)[:7]


def trilha(total, corte, eventos, fim, semente, caminho, notas_evento, tom, bpm):
    """A mesma trilha de lote_comum.trilha, com tom e andamento por vídeo: gancho em menor com tiques que sobem até o
    corte; depois, quatro acordes com marimba, baixo, bumbo, palmas e chimbal; sopro antes de cada troca de cena e sino
    depois; fechamento com o brinde."""
    m = S.Mesa(total, semente); rng = m.rng
    mi = lambda n: S.midi(n + tom)
    m.toca(S.pad(rng, [n + tom for n in (45, 52, 57, 60, 64)], corte + .1, ataque=.04, solta=.25, corte=1300), 0, g=.48, sala=.4, via="base")
    m.toca(S.sub(mi(33), corte), 0, g=.24, via="base")
    esc = [69, 72, 74, 76, 79, 81, 84, 86]
    for i, n in enumerate(esc):
        s = .05 + (corte - .2) * (1 - (1 - (i + 1) / len(esc)) ** .5)
        m.toca(S.marimba(mi(n), .22, .06), s, pan=-.4 + i * .11, g=.1 + .008 * i, sala=.5)
    m.toca(S.baque(66), corte, g=.42)
    bt = 60 / bpm
    acordes = [([48, 55, 60, 64], 36), ([43, 50, 55, 59], 31), ([45, 52, 57, 60], 33), ([41, 48, 53, 57], 29)]
    arpejo = [0, 2, 1, 3, 2, 1, 3, 2]
    t, k = corte, 0
    while t < fim - .05:
        notas, bx = acordes[k % 4]; compasso = min(4 * bt, fim - t)
        m.toca(S.pad(rng, [n + tom for n in notas], compasso, ataque=.08, solta=.25, corte=1500), t, g=.34, sala=.45, via="base")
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
    for s, n in notas_evento:
        m.toca(S.sino(mi(n), .9, 1.0, .35), s, pan=.15, g=.13, sala=.8, eco=.35)
    resto = total - fim
    m.toca(S.pad(rng, [n + tom for n in (48, 55, 60, 62, 64, 67)], resto, ataque=.05, solta=.5), fim, g=.46, sala=.5, via="base")
    for n in [60, 64, 67, 74]:
        m.toca(S.epiano(mi(n), resto, min(1.6, resto)), fim, g=.18, sala=.6)
    m.toca(S.bumbo(rng, 44, .26), fim, g=.44); m.abre(fim, .5, .14, .4)
    for i, n in enumerate([72, 76, 79, 84]):
        m.toca(S.marimba(mi(n), .9, .3), fim + .35 + .18 * i, pan=-.3 if i % 2 else .3, g=.16, sala=.8, eco=.35)
    S.tim_tim(m, [fim + 1.15, fim + 1.28], S.midi(88), S.midi(91), g=.26)      # o brinde fica sempre no mesmo tom
    m.fecha(caminho, saida=.55)
    return caminho


def faz(pasta, ordem):
    video = os.path.join(RAIZ, "posts", pasta, "reel.mp4")
    trab = os.path.join(TRAB, pasta); os.makedirs(trab, exist_ok=True)
    out = os.path.join(SAI, pasta); os.makedirs(out, exist_ok=True)
    total = dur(video)
    fim = fim_do_roteiro(pasta) or total - 2.75
    cenas = trocas_de_cena(video, fim)
    corte = cenas[0] if cenas and cenas[0] <= 4.2 else 2.6
    eventos = [c for c in cenas if c > corte + .5] + [fim]
    notas = [(e + .25, n) for e, n in zip(eventos[:-1], [72, 76, 79, 81, 84, 86, 88])]
    tom, bpm = TONS[ordem % len(TONS)], BPMS[ordem % len(BPMS)]
    wav = trilha(total, corte, eventos, fim, 20270000 + ordem, os.path.join(trab, "trilha.wav"), notas, tom, bpm)
    final = os.path.join(out, "reel.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{total:.3f}", "-movflags", "+faststart",
                    "-use_editlist", "0", final], check=True)
    print(f"ok {pasta[5:10]} {total:5.2f} s · corte {corte:.1f} · cenas {[round(e, 1) for e in eventos[:-1]]} · fim {fim:.2f} · tom {tom:+d} · {bpm} bpm", flush=True)


if __name__ == "__main__":
    pastas = sorted(os.path.basename(p) for p in glob.glob(os.path.join(RAIZ, "posts", "2027-0[12]-*reel*")))
    for i, p in enumerate(pastas):
        if not sys.argv[1:] or p[5:10] in sys.argv[1:]:
            faz(p, i)
