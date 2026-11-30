# -*- coding: utf-8 -*-
"""Segunda versão dos 4 Reels de dezembro que ficaram na fila (09, 11, 17 e 20/12), feita em 30/11/2026 para gerar mais
engajamento, sem regravar as cenas aprovadas:
- trilha original nos 4 (eram mudos), feita em código por lote_comum.trilha, no tempo das cenas, em -14 LUFS;
- nos 3 que viram Trial Reel (09, 11 e 17/12), um gancho de 1,5 s na frente, em tinta, com a frase grande e inteira desde o
  primeiro quadro (o começo original tinha o título pequeno, no alto).
O vídeo original entra inteiro, sem corte. Saída: lote1/saida_v2/<pasta>/reel.mp4 (a capa da grade não muda).

A base é o vídeo SEM gancho e SEM trilha: por padrão, o reel.mp4 do commit 2d2d3e1 (o último antes desta revisão), tirado do
git. Se o vídeo for refeito (números novos), passe a base nova: BASE_11=/caminho/reel.mp4 python3 reels_dez_v2.py 11
Nunca use como base o reel.mp4 que já tem gancho: ele entraria duas vezes.
python3 reels_dez_v2.py [09 11 17 20]
"""
import os, sys, subprocess, asyncio
from playwright.async_api import async_playwright
from lote_comum import K, A, LOTE, gancho, pagina, trilha

RAIZ = os.environ.get("REPO", "/home/claude/timtimcash-social")   # a pasta do repositório
COMMIT_BASE = "2d2d3e1"
SAI = os.path.join(LOTE, "saida_v2")
TRAB = os.path.join(LOTE, "trabalho_v2")
G = 1.5          # duração do gancho, em segundos
NB = " "

# pasta, gancho (sobretítulo, frase), cortes de cena do vídeo original (s) e começo do fechamento verde (s)
REELS = {
    "09": ("2026-12-09_reel-a-jornada-la-fora", ("Investimento no exterior", f"US${NB}12.000 enviados. <b>Quanto rendeu?</b>"),
           [2.8, 5.6, 8.6, 11.6], 15.4),
    "11": ("2026-12-11_reel-quatro-perguntas-antes-de-gastar", ("13º salário", "Antes de gastar o 13º, <b>4 perguntas.</b>"),
           [2.2, 4.0, 7.6, 11.2, 14.8], 18.4),
    "17": ("2026-12-17_reel-dolar-e-euro", ("Investimento no exterior", "Rendeu em euro. <b>Perdeu em reais.</b>"),
           [2.8, 5.0, 7.4, 9.9, 12.8, 16.7], 18.7),
    "20": ("2026-12-20_reel-seu-ano-num-arquivo", None, [2.9, 5.1, 7.9, 10.5, 14.0, 16.6], 19.3),
}
X264 = ["-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30",
        "-g", "30", "-keyint_min", "30", "-sc_threshold", "0"]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())


async def grava_gancho(html_path, saida):
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
                           *X264, "-an", saida], stdin=subprocess.PIPE)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--font-render-hinting=none"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        await pg.goto("file://" + html_path); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(700)
        for i in range(int(round(G * 30))):
            await pg.evaluate(f"render({i / 30:.5f})")
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=96))
        await b.close()
    ff.stdin.close(); ff.wait()


def faz(chave):
    pasta, gk, cortes, fim = REELS[chave]
    trab = os.path.join(TRAB, pasta); os.makedirs(trab, exist_ok=True)
    orig = os.environ.get("BASE_" + chave)
    if not orig:
        orig = os.path.join(trab, "base.mp4")
        with open(orig, "wb") as f:
            subprocess.run(["git", "-C", RAIZ, "show", f"{COMMIT_BASE}:posts/{pasta}/reel.mp4"], stdout=f, check=True)
    out_dir = os.path.join(SAI, pasta); os.makedirs(out_dir, exist_ok=True)
    d0 = dur(orig)
    if gk:
        html = pagina(gancho(*gk), "", f"function render(t){{ gancho(t, {G} + 1); }}")
        hp = os.path.join(trab, "gancho.html"); open(hp, "w", encoding="utf-8").write(html)
        gmp4 = os.path.join(trab, "gancho.mp4"); asyncio.run(grava_gancho(hp, gmp4))
        mudo = os.path.join(trab, "mudo.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", gmp4, "-i", orig, "-filter_complex",
                        "[0:v:0][1:v:0]concat=n=2:v=1:a=0[v]", "-map", "[v]", *X264, "-an", mudo], check=True)
        desl = G
    else:
        mudo = orig; desl = 0.0
    total = d0 + desl
    corte = desl if gk else cortes[0]
    eventos = [c + desl for c in (cortes if gk else cortes[1:])] + [fim + desl]
    notas = [(e + .25, n) for e, n in zip(eventos[:-1], [72, 76, 79, 81, 84, 86, 88])]
    wav = trilha(total, corte, eventos, fim + desl, 20261200 + int(chave), os.path.join(trab, "trilha.wav"), notas)
    final = os.path.join(out_dir, "reel.mp4")
    cv = ["-c:v", "copy"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mudo, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", *cv,
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{total:.3f}", "-movflags", "+faststart",
                    "-use_editlist", "0", final], check=True)
    print("ok", pasta, f"{d0:.2f} s -> {dur(final):.2f} s", "com gancho" if gk else "só trilha")


if __name__ == "__main__":
    for c in (sys.argv[1:] or list(REELS)):
        faz(c)
