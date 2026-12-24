# -*- coding: utf-8 -*-
"""Agenda e textos alternativos dos Stories animados (11/12/2026). Os textos alternativos saem do próprio roteiro
(stories.py), para dizerem exatamente o que o vídeo mostra. Story não leva legenda: só o vídeo.

python3 dados.py   # confere tamanhos e mostra a agenda
"""
import re, json
from stories import ST, DUR, FUNDO_TXT, fundo_de

NB = " "
# pasta -> (data e hora, como sai). "auto": o Metricool publica sozinho. "rascunho": guardado no Metricool, esperando
# a decisão do dono sobre a rota dos Stories de janeiro e fevereiro (o plano grátis só publica 20 por mês, e os dois meses já têm 20).
AGENDA = {
    "2026-12-18_story-13o-segunda-parcela": ("2026-12-18T10:00:00", "auto"),
    "2027-01-05_story-material-de-uso-coletivo": ("2027-01-05T10:00:00", "rascunho"),
    "2027-01-12_story-a-vista-ou-10x": ("2027-01-12T10:00:00", "rascunho"),
    "2027-01-19_story-iof-da-remessa": ("2027-01-19T10:00:00", "rascunho"),
    "2027-01-26_story-fevereiro-em-semanas": ("2027-01-26T10:00:00", "rascunho"),
    "2027-02-02_story-carnaval-e-feriado": ("2027-02-02T10:00:00", "rascunho"),
    "2027-02-16_story-informe-de-rendimentos": ("2027-02-16T10:00:00", "rascunho"),
}


def limpo(h):
    return re.sub(r"<[^>]+>", "", h).replace(NB, " ")


def brl(v, c):
    s = f"{v:,.{c}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s


def alt(s):
    a, b = (limpo(o.lstrip("*")) for o in s["op"])
    certa = "A" if s["op"][0].startswith("*") else "B"
    if isinstance(s["num"], tuple):
        v, c, p, su = s["num"]; num = f"{limpo(p)}{brl(v, c)}{su}"
    else:
        num = s["num"]
    nome, linha, pil = s["fim"]
    t = (f"Story de {int(DUR)} segundos, com trilha instrumental. Em fundo {FUNDO_TXT[fundo_de(s)]}, {limpo(s['eb']).lower()}: {limpo(s['gancho'])} "
         f"Depois, duas respostas: A, {a}; B, {b}. Uma barra enche: pense antes de ver a resposta. A resposta {certa} fica verde. "
         f"{limpo(s['rot'])}: {num}. {limpo(s['l1'])} {limpo(s['l2'])} Em verde-claro: {limpo(s['licao'])} {limpo(s['nota'])} "
         f"No fechamento verde, o logotipo do timtimcash: {nome} {linha} {pil}.")
    t = re.sub(r"\s+", " ", t).replace("..", ".").strip()
    assert len(t) <= 1000 and "—" not in t and "–" not in t, (s["pasta"], len(t))
    return t


if __name__ == "__main__":
    out = {}
    for s in ST:
        quando, modo = AGENDA[s["pasta"]]
        out[s["pasta"]] = {"quando": quando, "modo": modo, "alt": alt(s)}
        print(quando, modo, s["pasta"], len(out[s["pasta"]]["alt"]))
    json.dump(out, open("agenda.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
