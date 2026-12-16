# -*- coding: utf-8 -*-
"""Prepara a página de aprovação para publicar como Artifact: tira o esqueleto (doctype, html, head, body), põe o nome curto no título
e a descrição de busca. python3 publicavel.py <arquivo.html> "<título>" "<descrição de busca>" """
import sys, re
arq, titulo, busca = sys.argv[1:4]
s = open(arq, encoding="utf-8").read()
for t in ("<!doctype html>", '<html lang="pt-BR">', "<head>", "</head>", "<body>", "</body>", "</html>", '<meta charset="utf-8">'):
    s = s.replace(t, "", 1)
s = re.sub(r'<meta name="viewport"[^>]*>\n?', "", s, count=1)
s = re.sub(r"<title>.*?</title>", f'<title>{titulo}</title>\n<meta name="claude:search" content="{busca}">', s, count=1, flags=re.S)
open(arq, "w", encoding="utf-8").write(s.lstrip())
print(arq, len(s), s[:160].replace("\n", " "))
