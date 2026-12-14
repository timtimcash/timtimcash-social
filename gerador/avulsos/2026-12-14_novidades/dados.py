# -*- coding: utf-8 -*-
"""Textos dos posts das novidades do site de 13/12/2026 (build 2026-12-14.4): fatura do cartão em PDF e Inflação pessoal.
python3 dados.py   confere tamanhos e regras de texto e grava agenda.json"""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))

ALT_FATURA = ("{tipo} de 22 segundos, com trilha instrumental. Abre em fundo claro com a pergunta: ainda digita a fatura do cartão? "
              "Um arquivo PDF e uma seta: agora é só o PDF, de qualquer banco. Telas reais do timtimcash no "
              "celular, com dados de exemplo. Em Importar, a aba Fatura, destacada, diz que a fatura entra pelo PDF de qualquer banco; um "
              "toque em Escolher arquivo. Depois, a pergunta em qual cartão as compras entram, com o Cartão de crédito, que fecha dia 3 e "
              "vence dia 10. Na revisão: 11 lançamentos lidos do PDF, em 1 página; a soma das compras e dos estornos, "
              "R$ 1.947,05, confere com o total impresso na fatura. Em seguida, as compras com a categoria sugerida, como Mercado e "
              "Padaria e lanches. Três marcas de certo: lido no seu aparelho, o arquivo do PDF não é enviado; o pagamento fica de fora, "
              "nada conta duas vezes; tudo passa pela revisão. Fecha em verde: fatura do cartão em PDF, no timtimcash. No plano Grátis, "
              "uma importação por mês. No Premium, sem limite. Link na bio.")

LEGENDA_FATURA = (
    "Ainda digita a fatura do cartão? Agora é só o PDF.\n\n"
    "No timtimcash, a fatura entra pelo arquivo do banco: o PDF da fatura, de qualquer banco. Em Importar, toque em Fatura, "
    "escolha o PDF e diga em qual cartão as compras entram. Cada compra vai para a fatura pela própria data.\n\n"
    "Na revisão, o site confere se a soma das compras bate com o total impresso na fatura, e cada compra já vem com uma categoria "
    "sugerida pelo nome do estabelecimento. O pagamento da fatura anterior fica de fora, para não contar duas vezes.\n\n"
    "O PDF é lido no seu aparelho: o arquivo não é enviado. Se tiver senha, ela é pedida na hora e não é guardada.\n\n"
    "E você, como lança a fatura hoje: à mão, por planilha ou não lança?\n\n"
    "No plano Grátis, uma importação por mês, no computador ou no celular. No timtimcash Premium, sem limite.\n\n"
    "Tela real do timtimcash, com dados de exemplo.\n\n"
    "Acesse pelo navegador, no computador ou no celular: timtimcash.com\n\n"
    "#cartaodecredito #faturadocartao #organizacaofinanceira #financaspessoais #timtimcash"
)

import sys; sys.path.insert(0, AQUI)
from inflacao_pessoal import LEGENDA as LEGENDA_INFLACAO, ALT as ALT_INFLACAO   # os números saem da tela (ver inflacao_pessoal.py)

POSTS = [
    {"pasta": "2026-12-17_story-fatura-em-pdf", "data": "2026-12-17T10:00:00", "tipo": "STORY", "arquivo": "story.mp4",
     "texto": "", "alt": ALT_FATURA.format(tipo="Story"), "no_lugar_de": "Story Dólar e euro (463650994)"},
    {"pasta": "2027-01-07_reel-fatura-em-pdf", "data": "2027-01-07T10:00:00", "tipo": "REEL", "arquivo": "reel.mp4", "capa": "capa.jpg",
     "texto": LEGENDA_FATURA, "alt": ALT_FATURA.format(tipo="Reel"), "no_lugar_de": "Reel Lance em 5 segundos (capa verde suave)"},
    {"pasta": "2027-01-23_reel-inflacao-pessoal", "data": "2027-01-23T10:00:00", "tipo": "REEL", "arquivo": "reel.mp4", "capa": "capa.jpg",
     "texto": LEGENDA_INFLACAO, "alt": ALT_INFLACAO, "no_lugar_de": "Reel O seu 2026 numa cascata (capa tinta)",
     "refazer": "12/01/2027, com o IPCA de dezembro de 2026 (inflacao_pessoal.py)"},
]

if __name__ == "__main__":
    for p in POSTS:
        for campo in ("texto", "alt"):
            assert "—" not in p[campo] and "–" not in p[campo] and " app" not in p[campo].lower().replace("aparelho", "")
        assert len(p["alt"]) <= 1000, (p["pasta"], len(p["alt"]))
        assert len(p["texto"]) < 2200 and p["texto"].count("#") <= 5
        print(p["pasta"], "alt", len(p["alt"]), "texto", len(p["texto"]))
    json.dump(POSTS, open(os.path.join(AQUI, "agenda.json"), "w"), ensure_ascii=False, indent=1)
