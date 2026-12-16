# -*- coding: utf-8 -*-
"""Peças comuns dos carrosséis de março e abril de 2027 (1080 x 1350), por cima do kit aprovado (kit/carrossel.py).
Telas reais: telas/<pasta>/*.png e caixas.json (px CSS; a foto tem escala 3), capturadas no build 2026-12-14.4, conta de exemplo."""
import json, os, sys
from decimal import Decimal as D, ROUND_HALF_UP

AQUI = os.path.dirname(os.path.abspath(__file__))
M = os.path.dirname(AQUI)                                        # a pasta que tem ger/, telas/ e, fora do repositório, saida/ e trabalho/
_g = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))       # gerador/, quando este arquivo está em gerador/semanas/2027-03/ger/
GER = os.environ.get("TTC_GERADOR") or (_g if os.path.isdir(os.path.join(_g, "semanas", "2026-11", "kit")) else "/home/claude/timtimcash-social/gerador")
sys.path.insert(0, os.path.join(GER, "semanas", "2026-11", "kit"))   # o kit aprovado dos carrosséis, o mesmo de janeiro e fevereiro
from carrossel import *          # noqa: F401,F403

SAIDA_M = os.environ.get("MARABR_SAIDA") or M + "/saida"
TELAS = os.environ.get("MARABR_TELAS") or M + "/telas"
MENOS = "−"
CINZA_CLARO, CINZA_MEDIO, CINZA_ESCURO = "#E6E3DA", "#D4D2C8", "#B9B5A8"
VERMELHO_SUAVE, AMBAR_SUAVE, CORAL_PALIDO = "#FBEAEA", "#FBF1DC", "#F6D9CD"
TINTA_2, TINTA_FIO = "#1C241D", "#2E382F"
DESTAQUE = {"papel": BRAND_DARK, "tinta": MENTA, "suave": BRAND_DEEP, "verde": "#fff"}

I_DOC = '<path d="M7 3.5h7l4 4V20.5H7z"/><path d="M14 3.5v4h4M9.5 12h5M9.5 15.5h5"/>'
I_BANCO = '<path d="M12 3.5 20.5 8h-17z"/><path d="M5 11v6.5M9.7 11v6.5M14.3 11v6.5M19 11v6.5"/><path d="M3.5 20.5h17"/>'
I_SAUDE = '<path d="M12 20s-7.5-4.4-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.6-7.5 10-7.5 10z"/><path d="M12 10.5v5M9.5 13h5"/>'
I_LIVRO = '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v14.5H6.5A2.5 2.5 0 0 0 4 20z"/><path d="M4 20a2.5 2.5 0 0 0 2.5 2H20v-4.5"/>'
I_PESSOAS = '<circle cx="9" cy="8.5" r="3.2"/><path d="M3 19.5c.6-3.3 3-5 6-5s5.4 1.7 6 5"/><circle cx="17" cy="9.5" r="2.4"/><path d="M16.5 14.6c2.300.2 3.900 1.600 4.500 4.400"/>'
I_CHAVE = '<circle cx="8" cy="14.5" r="4"/><path d="M11 11.500 20 3M16.500 6.500l2.500 2.500M14 9l2 2"/>'
I_SETA_DIR = '<path d="M5 12h14M13 6l6 6-6 6"/>'
I_LUPA = '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>'
I_CAIXA = '<path d="M3.5 8 12 3.5 20.5 8v8.500L12 21l-8.500-4.500z"/><path d="M3.5 8 12 12.500 20.500 8M12 12.500V21"/>'
I_TAG = '<path d="M3.5 12.500V4.500h8l9 9-8 8z"/><circle cx="8" cy="9" r="1.300"/>'
I_FERRAMENTA = '<path d="M14.500 6.500a4 4 0 0 0 5 5L12 19a2.500 2.500 0 0 1-3.500-3.500z"/><path d="M14.500 6.500 17 4"/>'
I_PIX = '<path d="M12 3.500 20.500 12 12 20.500 3.500 12z"/><path d="M8 8l4 4 4-4M8 16l4-4 4 4"/>'
I_NOTAS = '<rect x="2.5" y="6.5" width="19" height="11" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/>'
I_PERCENT = '<path d="M5 19 19 5"/><circle cx="7.500" cy="7.500" r="2.500"/><circle cx="16.500" cy="16.500" r="2.500"/>'
I_COROA = '<path d="M4 18h16M4.500 15 3 7l5 3.500L12 5l4 5.500L21 7l-1.500 8z"/>'
for _n, _v in list(globals().items()):
    if _n.startswith("I_") and isinstance(_v, str):
        globals()[_n] = _v.replace(".500", ".5").replace(".300", ".3").replace(".600", ".6").replace(".400", ".4").replace(".200", ".2").replace(".900", ".9")


def q2(v):
    return D(str(v)).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def reais(v, cent=True):
    return brl(float(v), cent)


def item(ip, titulo, sub, ultimo=False, tam_t=36, tam_s=28, n=None, pad=26):
    """Linha com ícone em azulejo (ou número), título e apoio."""
    esq = azulejo(ip) if n is None else (f"<div class='azulejo' style='width:84px;height:84px;flex:none;font-size:44px;font-weight:700;"
                                         f"letter-spacing:-.04em;color:{BRAND_DARK}'>{n}</div>")
    return f"""<div style='display:flex;gap:28px;align-items:center;padding:{pad}px 0;{'' if ultimo else f'border-bottom:2px solid {FIO};'}'>
  {esq}
  <div><div style='font-size:{tam_t}px;font-weight:700;letter-spacing:-.03em;line-height:1.15'>{titulo}</div>
  <div style='font-size:{tam_s}px;color:{MUTED};margin-top:8px;line-height:1.32;text-wrap:balance'>{sub}</div></div></div>"""


def nota(txt, centro=False, extra=""):
    return f"<div class='nota' style='{'text-align:center;' if centro else ''}{extra}'>{txt}</div>"


def fonte(txt, rotulo="Fonte:"):
    return f"<div class='nota' style='line-height:1.35'><b style='font-weight:700;color:{INK}'>{rotulo}</b> {txt}</div>"


def cartao(html, pad="34px 40px", extra=""):
    return f"<div class='card' style='padding:{pad};{extra}'>{html}</div>"


def faixa(icone, txt, fundo=AMBAR_SUAVE, cor=AMBER_TEXT, tam=28, mt=24):
    return f"""<div style='display:flex;gap:22px;align-items:flex-start;margin-top:{mt}px;padding:24px 30px;border-radius:22px;background:{fundo}'>
    {svg_icone(icone, 40, cor, 2.2)}<div style='font-size:{tam}px;line-height:1.36;color:{INK};text-wrap:balance'>{txt}</div></div>"""


def cx(pasta):
    return json.loads(open(os.path.join(TELAS, pasta, "caixas.json"), encoding="utf-8").read().replace(" ", " ").replace(" ", " "))


def tela(pasta, nome):
    return os.path.join(TELAS, pasta, nome)


def rec(pasta, nome, y0, y1, largura=640, x0=0, x1=390, raio=24):
    """Recorte de uma tela real, em px CSS (a foto tem escala 3)."""
    return recorte(tela(pasta, nome), int(round(y0 * 3)), int(round(y1 * 3)), largura=largura, x0=int(round(x0 * 3)), x1=int(round(x1 * 3)), raio=raio)


def slide_tela(sobre, titulo, texto, recorte_html, idx, T, extra_nota="", tam_h=66, tam_p=34, mt=34):
    return slide("light", EXTRA + f"""
<div class='eyebrow'>{sobre}</div>
<div class='h3' style='font-size:{tam_h}px'>{titulo}</div>
<div class='p' style='margin-top:16px;font-size:{tam_p}px'>{texto}</div>
<div class='visual' style='margin-top:{mt}px'>{recorte_html}{NOTA_TELA}{extra_nota}</div>""", idx, T)


def gerar(posts, argv):
    so = [a for a in argv if not a.startswith("-")] or None
    return renderizar(posts, saida=SAIDA_M, so=so)
