# -*- coding: utf-8 -*-
"""Monta o conteúdo de cada post de março e abril de 2027 para o Metricool (blogId 7153914), com a mídia do commit informado.
python3 agenda_metricool.py <hash do commit> [mar|abr]  ->  trabalho/agenda_<mes>.json"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
H = sys.argv[1]; RAW = f"https://raw.githubusercontent.com/timtimcash/timtimcash-social/{H}/posts/"
IG = lambda t: {"type": t, "showReelOnFeed": True, "isAiGenerated": False, "isPaidPartnership": False}
REPO_POSTS = "/home/claude/timtimcash-social/posts"


def monta(p):
    pasta = p["pasta"]; d = os.path.join(REPO_POSTS, pasta)
    info = {"autoPublish": True, "draft": False, "firstCommentText": "", "hasNotReadNotes": False, "descendants": [], "shortener": False,
            "providers": [{"network": "instagram"}], "publicationDate": {"dateTime": p["iso"], "timezone": "America/Sao_Paulo"}}
    if p["tipo"] == "carrossel":
        fs = sorted(f for f in os.listdir(d) if re.fullmatch(r"\d\d\.jpg", f)); assert len(fs) == len(p["alt"]), pasta
        info.update(text=p["legenda"], media=[RAW + pasta + "/" + f for f in fs], mediaAltText=list(p["alt"]), instagramData=IG("POST"))
    elif p["tipo"] == "reel":
        assert os.path.isfile(d + "/reel.mp4") and os.path.isfile(d + "/capa.jpg"), pasta
        info.update(text=p["legenda"], media=[RAW + pasta + "/reel.mp4"], videoThumbnailUrl=RAW + pasta + "/capa.jpg", mediaAltText=[p["alt"]], instagramData=IG("REEL"))
    else:
        assert os.path.isfile(d + "/story.mp4"), pasta
        info.update(text="", media=[RAW + pasta + "/story.mp4"], mediaAltText=[p["alt"]], instagramData=IG("STORY"))
    for a in info["mediaAltText"]: assert isinstance(a, str) and 0 < len(a) <= 1000, (pasta, len(a))
    assert len(info["text"]) < 2200
    return {"pasta": pasta, "date": p["iso"] + "-03:00", "info": info}


if __name__ == "__main__":
    for mes in (sys.argv[2:] or ["mar", "abr"]):
        D = __import__("dados_" + mes)
        saida = [monta(p) for p in D.POSTS if p["pasta"] != "2027-03-09_story-iof-da-remessa"]
        arq = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "trabalho", f"agenda_{mes}.json")
        json.dump(saida, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(mes, len(saida), "posts ->", arq, sum(len(json.dumps(x["info"], ensure_ascii=False)) for x in saida), "caracteres")
