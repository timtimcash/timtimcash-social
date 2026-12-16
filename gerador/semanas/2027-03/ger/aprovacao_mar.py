# -*- coding: utf-8 -*-
"""Página de aprovação de março de 2027: os 20 posts prontos (8 carrosséis, 7 Reels e 5 Stories), com arte, vídeo com som, legenda,
texto alternativo, fontes e o que ainda é provisório.
python3 /home/claude/timtimcash-social/gerador/aprovacao.py aprovacao_mar.py <saida> <arquivo.html>"""
import os, sys, json, datetime
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
MES = os.environ.get("MARABR_MES", "mar")
D = __import__("dados_" + MES)
SAIDA = os.environ.get("MARABR_SAIDA") or os.path.join(os.path.dirname(AQUI), "saida")
REPO = "/home/claude/timtimcash-social"
FUSO = "horário de Brasília (America/Sao_Paulo, UTC−3)"
DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
IOF_ALT = json.load(open(os.path.join(REPO, "gerador/avulsos/2026-12-11_stories/agenda.json"), encoding="utf-8"))["2027-01-19_story-iof-da-remessa"]["alt"]

POSTS = []
for i, d in enumerate(sorted(D.POSTS, key=lambda p: p["iso"]), 1):
    dt = datetime.date.fromisoformat(d["iso"][:10]); ds = DIAS[dt.weekday()]
    p = dict(n=i, pasta=d["pasta"], plataforma="Instagram", tema=d["tema"], iso=d["iso"], hora="10h00", titulo_curto=d["curto"],
             data_longa=f"{ds}, {dt.day}{'º' if dt.day == 1 else ''} de {MESES[dt.month - 1]} de {dt.year}", data_curta=f"{ds}, {dt:%d/%m/%Y}", data_mockup=f"{dt.day} de {MESES[dt.month - 1]}",
             status_tipo="novo", status_atual="Novo", fontes=d.get("fontes", []))
    rot = {"Funcionalidade": "Funcionalidade do site", "Premium": "Post do Premium", "": "Educação e época"}[d.get("dest", "")]
    just = [("Por que neste dia", d["porque"])]
    if d.get("nota"): just.append(("O que ainda pode mudar", d["nota"]))
    if d["tipo"] == "carrossel":
        n = len(d["alt"]); p.update(tipo="carrossel", formato=f"Carrossel de {n} imagens no feed (1080 × 1350, 4:5)", formato_curto=f"Carrossel de {n} imagens", pilar=rot + " · capa " + {"papel": "papel", "tinta": "tinta", "suave": "verde suave", "verde": "verde"}[d["fundo"]],
                                 slides=d["alt"], legenda=d["legenda"], imagens_dir=SAIDA)
        just.append(("Texto alternativo", "Cada imagem leva a descrição que aparece em “Imagens e texto alternativo”, logo abaixo da arte."))
    elif d["tipo"] == "reel":
        base = os.path.join(SAIDA, d["pasta"])
        p.update(tipo="reel", som=True, formato=f"Reel de {d['dur']} segundos, com trilha (1080 × 1920, 9:16), com capa própria na grade", formato_curto=f"Reel de {d['dur']} s",
                 pilar=rot + " · capa " + {"papel": "papel", "tinta": "tinta", "suave": "verde suave", "verde": "verde"}[d["fundo"]], slides=[d["alt"]], legenda=d["legenda"],
                 video=os.path.join(base, "reel.mp4"), capa=os.path.join(base, "capa.jpg"), previa=os.path.join(base, "previa.mp4"))
        just.append(("Texto alternativo", d["alt"]))
    else:
        base = os.path.join(SAIDA, d["pasta"]); alt = d.get("alt") or IOF_ALT
        p.update(tipo="reel", rotulo="Story", som=True, formato="Story animado de 13 segundos, com trilha (1080 × 1920, 9:16). Fica 24 horas no ar e não entra na grade", formato_curto="Story de 13 s",
                 pilar="Story · Responda de cabeça", slides=[alt], legenda="Story não leva legenda: só o vídeo.",
                 video=os.path.join(base, "story.mp4"), capa=os.path.join(base, "capa.jpg"), previa=os.path.join(base, "previa.mp4"))
        just.append(("Texto alternativo", alt))
    p["justificativa"] = just
    POSTS.append(p)

fontes, vistos = [], set()
for p in POSTS:
    for t, u in p.get("fontes", []):
        if u not in vistos: vistos.add(u); fontes.append((t, u))

_cfg = D.PAGINA
itens = [("fixado", os.path.join(REPO, "posts/2026-09-30_comece-por-aqui/01.jpg"), "fixado")]
for p in reversed(POSTS):
    if p.get("rotulo") == "Story": continue
    itens.append((p["data_curta"].split(", ")[1][:5], p["capa"] if p["tipo"] == "reel" else os.path.join(SAIDA, p["pasta"], "01.jpg"), p["tipo"]))
itens += [(r, c, t) for r, c, t in _cfg["grade_antes"]]
for _, c, _ in itens: assert os.path.isfile(c), c
CONFIG = dict(titulo_pagina=_cfg["titulo_pagina"], eyebrow=_cfg["eyebrow"], h1=_cfg["h1"], sub=_cfg["sub"], chave=_cfg["chave"], resumo_titulo=_cfg["resumo_titulo"],
              largura_imagens=720, aprovar_todos=True, notas=_cfg["notas"], fontes=fontes,
              grade_mes=dict(titulo="Prévia da grade do perfil", legenda=_cfg["grade_legenda"], nota=_cfg["grade_nota"], itens=itens))
