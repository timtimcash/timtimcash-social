# -*- coding: utf-8 -*-
"""2 Stories estáticos (1080 × 1920) para o dono publicar pelo aplicativo do Instagram, com o adesivo de enquete no espaço
livre do meio. Zona segura dos Stories: nada importante acima de 280 px nem abaixo de 1600 px."""
import os
from playwright.sync_api import sync_playwright
from lote_comum import K, A, LOTE

NB = " "
SAI = os.path.join(LOTE, "saida_s"); os.makedirs(SAI, exist_ok=True)

def story(fundo, eb, pergunta, opcoes, post):
    ops = " ou ".join(f"<b>{o}</b>" for o in opcoes)
    corpo = f"""{K.logo(fundo)}
  <div style="position:absolute;left:90px;top:430px;width:900px">
    <div class="eyebrow">{eb}</div>
    <div class="h1" style="font-size:104px;margin-top:28px">{pergunta}</div>
    <div style="margin-top:30px;font-size:40px;font-weight:500;color:{A.BRAND_DEEP};letter-spacing:-.02em">{ops}</div>
  </div>
  <div style="position:absolute;left:90px;top:1430px;width:900px;display:flex;align-items:center;gap:22px">
    <span style="display:inline-flex;align-items:center;height:84px;padding:0 36px;border-radius:999px;background:{A.INK};color:#fff;font-size:34px;font-weight:600">Post novo no perfil</span>
    <span style="font-size:36px;font-weight:700;letter-spacing:-.02em;color:{A.INK}">{post}</span>
  </div>"""
    return K.pagina_capa(corpo, "", fundo=fundo)

ST = [("story_2026-12-12_enquete-semana.png", story("suave", "Enquete", "Você sabe quanto pode gastar por semana?", ["Sei", "Ainda não"], "Quanto dá por semana?")),
      ("story_2026-12-18_enquete-casal.png", story("papel", "Enquete", "Na sua casa, as contas são divididas como?", ["Meio a meio", "Pela renda"], "Meio a meio ou pela renda?"))]

with sync_playwright() as p:
    b = p.chromium.launch(args=["--font-render-hinting=none"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    for nome, html in ST:
        hp = os.path.join(SAI, nome.replace(".png", ".html")); open(hp, "w", encoding="utf-8").write(html)
        pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(SAI, nome)); print("ok", nome)
    b.close()
