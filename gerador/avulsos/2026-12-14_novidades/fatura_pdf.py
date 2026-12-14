# -*- coding: utf-8 -*-
"""Vídeo "Fatura do cartão em PDF" (14/12/2026), para a novidade do site de 13/12/2026: importar a fatura em PDF de qualquer banco.
Sai duas vezes, com o mesmo vídeo: Story em 17/12/2026 (no lugar do Story "Dólar e euro") e Reel da grade em 07/01/2027 (no lugar
de "Lance em 5 segundos", com a mesma cor de capa, verde suave, para a regra das capas continuar valendo).

Telas reais: build 2026-12-14.4 no celular (390 x 760, escala 3), relógio em 17/12/2026 10:00, conta fictícia com um cartão de
crédito (fecha dia 3, vence dia 10) e uma fatura FICTÍCIA em PDF ("Banco Exemplo", 10 compras de novembro em lojas inventadas,
R$ 1.947,05, mais o pagamento da fatura anterior). Fotos em telas/fatura/ (a, b, c1, c2) e caixas em telas/fatura/caixas.json.
O que o vídeo diz vem da própria tela do site (aba Fatura da janela Importar e o aviso da revisão):
- "o PDF da fatura, de qualquer banco"; "O pagamento da fatura fica de fora, para não contar duas vezes";
- "O PDF é lido aqui, no seu aparelho: o arquivo não é enviado";
- "11 lançamentos lidos do PDF, em 1 página. A soma das compras e dos estornos, R$ 1.947,05, confere com o total impresso na fatura."
- cada compra com categoria sugerida pelo nome do estabelecimento (Mercado, Padaria e lanches, Combustível, Farmácia...).
Plano: importar é do Grátis, uma importação por mês; sem limite no Premium (_plnImportTravada, build 2026-12-14.4).

python3 fatura_pdf.py  |  REEL_PREVIA="0.4 2.5 5 9 12.5 14.5 17 19.5" python3 fatura_pdf.py
"""
import os, sys, json, shutil, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "semanas", "2027-01", "equipes", "jr"))
sys.path.insert(0, os.path.join(AQUI, "..", "2026-11-30_crescimento-lote1"))
import comum as C                                   # noqa: E402  (kit janfev: K, A, camadas, some, pagina)
from reels_janfev_som import trilha                 # noqa: E402
K, A = C.K, C.A

PASTA = "2026-12-17_story-fatura-em-pdf"
TELAS = os.path.join(AQUI, "telas", "fatura")
SAIDA = os.path.join(AQUI, "saida", PASTA)
TRAB = os.path.join(AQUI, "trabalho", "fatura")
CX = json.load(open(os.path.join(TELAS, "caixas.json"), encoding="utf-8"))

# ---------------------------------------------------------------- o que a tela mostra (conferido)
assert CX["a"]["aba"][4] == "Fatura" and "O PDF é lido aqui, no seu aparelho: o arquivo não é enviado" in CX["a"]["texto"]
assert "o PDF da fatura, de qualquer banco" in CX["a"]["texto"] and "O pagamento da fatura fica de fora, para não contar duas vezes" in CX["a"]["texto"]
assert CX["b"]["botao"][4].strip() == "1 Cartão de crédito fecha dia 3 · vence dia 10"
assert CX["c1"]["resumo"][4] == ("11 lançamentos lidos do PDF, em 1 página. A soma das compras e dos estornos, R$ 1.947,05, "
                                 "confere com o total impresso na fatura.")
assert [c[4] for c in CX["c2"]["chips"] if c[5] == "BUTTON"][:2] == ["Mercado sugerida", "Padaria e lanches sugerida"]
assert CX["c2"]["rodape"][4] == "Importar 10 linhas" and not [e for e in CX["erros"] if "404" not in e]
caixa = lambda b: [round(v, 1) for v in b[:4]]
ABA, ESCOLHER, BOTAO = caixa(CX["a"]["aba"]), caixa(CX["a"]["escolher"]), caixa(CX["b"]["botao"])
AVISO, CHIP1, CHIP2 = caixa(CX["c1"]["resumo"]), caixa(CX["c2"]["chips"][0]), caixa(CX["c2"]["chips"][2])

# ---------------------------------------------------------------- tempos (s)
H_SAI = 3.0
T1, T2, T3, T4 = (3.05, 7.4), (7.45, 10.9), (10.95, 16.2), (16.25, 19.0)
TROCA = 13.6                       # na revisão, a foto do aviso dá lugar à das compras
FIM = 19.05
DUR = round(FIM + 2.75, 2)
TOPO1, TOPO2, TOPO3A, TOPO3B = 252, 190, 118, 138

ICO_PDF = (f'<svg width="300" height="370" viewBox="0 0 30 37" fill="none"><path d="M2 2.5A1.5 1.5 0 0 1 3.5 1h15.5l9 9v24.5a1.5 1.5 0 0 1-1.5 1.5h-23A1.5 1.5 0 0 1 2 34.5z" '
           f'fill="#fff" stroke="{A.FIO}" stroke-width=".9"/><path d="M19 1v7.5a1.5 1.5 0 0 0 1.5 1.5H28" stroke="{A.FIO}" stroke-width=".9" fill="#F3F1EA"/>'
           f'<path d="M7 15.5h16M7 19.5h16M7 23.5h11" stroke="{A.FIO}" stroke-width="1.1" stroke-linecap="round"/>'
           f'<rect x="5.5" y="27" width="13" height="6.5" rx="1.6" fill="{K.CORAL_FORTE}"/>'
           f'<text x="12" y="31.9" text-anchor="middle" font-family="Inter" font-weight="700" font-size="4.6" fill="#fff">PDF</text></svg>')
def check(cor="#fff", tam=40):
    return (f'<svg width="{tam}" height="{tam}" viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="3.2" stroke-linecap="round" '
            f'stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
LISTA = [("Lido no seu aparelho.", "O arquivo do PDF não é enviado."),
         ("O pagamento fica de fora.", "Nada conta duas vezes."),
         ("Tudo passa pela revisão.", "E a soma confere com a fatura.")]

CSS = f"""
#h{{background:{A.BG}}}
#hEye{{position:absolute;left:92px;top:300px}}
#q{{position:absolute;left:90px;top:356px;width:900px;font-size:112px;line-height:.98;font-weight:700;letter-spacing:-.05em;color:{A.INK};text-wrap:balance}}
#doc{{position:absolute;left:90px;top:900px;width:300px;height:370px;opacity:0;filter:drop-shadow(0 26px 40px rgba(15,20,16,.18))}}
#seta{{position:absolute;left:430px;top:1040px;opacity:0}}
#hSub{{position:absolute;left:560px;top:960px;width:440px;font-size:58px;line-height:1.08;font-weight:700;letter-spacing:-.04em;color:{A.INK};opacity:0}}
#hSub b{{color:{A.BRAND_DARK}}}
#hNota{{position:absolute;left:560px;top:1180px;width:430px;font-size:36px;line-height:1.3;font-weight:500;letter-spacing:-.02em;color:{A.MUTED};opacity:0}}
.tit{{font-size:64px}}
.it{{position:absolute;left:90px;width:900px;display:flex;gap:34px;align-items:flex-start;opacity:0}}
.it i{{flex:none;width:84px;height:84px;border-radius:50%;background:{A.BRAND};display:flex;align-items:center;justify-content:center;margin-top:4px}}
.it div{{font-size:50px;line-height:1.16;font-weight:700;letter-spacing:-.035em;color:{A.INK}}}
.it div span{{display:block;font-weight:500;color:{A.MUTED};font-size:44px;margin-top:6px;letter-spacing:-.025em}}
#it0{{top:620px}} #it1{{top:930px}} #it2{{top:1240px}}
"""

EXTRA1 = K.aneis("aAba") + K.toques("esc")
EXTRA2 = K.aneis("aCartao") + K.toques("cart")
EXTRA3 = K.aneis("aAviso", "aChip1", "aChip2")
CORPO = f"""
<div class="cena papel" id="c">
  <div class="tit" id="t1">Em Importar, toque em <b>Fatura</b> e escolha o PDF do banco.</div>
  <div class="nota" id="n1">{K.NOTA}</div>
  <div class="janela" id="j1">{C.camadas("s1", [("fa", os.path.join(TELAS, "a-importar-fatura.png"))], EXTRA1)}</div>

  <div class="tit" id="t2">Diga em qual <b>cartão</b> as compras entram.</div>
  <div class="nota" id="n2">{K.NOTA}</div>
  <div class="janela" id="j2">{C.camadas("s2", [("fb", os.path.join(TELAS, "b-qual-cartao.png"))], EXTRA2)}</div>

  <div class="tit" id="t3">A soma confere, e cada compra já vem com <b>categoria</b>.</div>
  <div class="nota" id="n3">{K.NOTA}</div>
  <div class="janela" id="j3">{C.camadas("s3", [("fc1", os.path.join(TELAS, "c1-revisao.png")), ("fc2", os.path.join(TELAS, "c2-revisao-linhas.png"))], EXTRA3)}</div>

  <div class="tit" id="t4">E o seu arquivo fica com você.</div>
  {"".join(f'<div class="it" id="it{k}"><i>{check()}</i><div>{a}<span>{b}</span></div></div>' for k, (a, b) in enumerate(LISTA))}
</div>

<div class="cena papel" id="h">
  <div class="eyebrow" id="hEye">Fatura do cartão</div>
  <div id="q">Ainda digita a fatura do cartão?</div>
  <div id="doc">{ICO_PDF}</div>
  <div id="seta"><svg width="96" height="60" viewBox="0 0 96 60" fill="none" stroke="{A.BRAND}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M6 30h80M62 8l24 22-24 22"/></svg></div>
  <div id="hSub">Agora é só o <b>PDF</b>, de qualquer banco.</div>
  <div id="hNota">Novo no timtimcash.</div>
</div>

{K.fim("Fatura do cartão em PDF, no timtimcash", "No plano Grátis, uma importação por mês. No Premium, sem limite.")}
"""

JS = f"""
const H_SAI={H_SAI}, T1={list(T1)}, T2={list(T2)}, T3={list(T3)}, T4={list(T4)}, FIM={FIM}, TROCA={TROCA};
poeAnel('aAba', {ABA}, 8); poeToque('esc', {ESCOLHER[0] + ESCOLHER[2] / 2}, {ESCOLHER[1] + ESCOLHER[3] / 2});
poeAnel('aCartao', {BOTAO}, 8); poeToque('cart', {BOTAO[0] + 120}, {BOTAO[1] + BOTAO[3] / 2});
poeAnel('aAviso', {AVISO}, 10); poeAnel('aChip1', {CHIP1}, 7); poeAnel('aChip2', {CHIP2}, 7);
function render(t){{
  // 1. gancho: a pergunta, o PDF e a resposta
  $('q').style.transform = `translateY(${{-10*pout(t, 0, 1.2)}}px)`;
  const d = $('doc'); d.style.opacity = lin(t, .35, .55); d.style.transform = `translateY(${{(1-pback(t, .35, .95))*60}}px) rotate(${{-4 + 4*pout(t, .35, 1.1)}}deg)`;
  aparece('seta', t, .9, 0, 0, .35); $('seta').style.transform = `translateX(${{-30*(1-pout(t, .9, 1.3))}}px)`;
  aparece('hSub', t, 1.15, 0, 24, .4); aparece('hNota', t, 1.6, 0, 18, .4);
  saiCima('h', t, H_SAI);
  // 2. Importar, aba Fatura, Escolher arquivo
  titulo('t1', t, T1[0], T1[1]); janela('j1', t, T1[0], T1[1]); janela('n1', t, T1[0], T1[1]);
  pan('s1', {TOPO1}); anel('aAba', t, T1[0]+.8, T1[0]+2.5); toque('esc', t, T1[0]+2.9);
  // 3. em qual cartão
  titulo('t2', t, T2[0], T2[1]); janela('j2', t, T2[0], T2[1]); janela('n2', t, T2[0], T2[1]);
  pan('s2', {TOPO2}); anel('aCartao', t, T2[0]+.8, T2[1]-.6); toque('cart', t, T2[0]+2.3);
  // 4. a revisão: o aviso da soma e as categorias sugeridas
  titulo('t3', t, T3[0], T3[1]); janela('j3', t, T3[0], T3[1]); janela('n3', t, T3[0], T3[1]);
  so(['fc1','fc2'], t < TROCA ? 0 : 1);
  pan('s3', {TOPO3A} + ({TOPO3B}-{TOPO3A})*(t < TROCA ? 0 : 1));
  anel('aAviso', t, T3[0]+.75, TROCA-.25); $('aAviso').style.visibility = t < TROCA ? 'visible' : 'hidden';
  anel('aChip1', t, TROCA+.35, T3[1]); anel('aChip2', t, TROCA+.75, T3[1]);
  $('aChip1').style.visibility = $('aChip2').style.visibility = t >= TROCA ? 'visible' : 'hidden';
  // 5. o arquivo fica com você
  titulo('t4', t, T4[0], FIM-.05);
  [0,1,2].forEach(k => some('it'+k, t, T4[0]+.25+.45*k, FIM-.05, 30));
  // 6. fechamento verde
  sobe('fim', t, FIM);
}}
"""


def capa(fundo="suave"):
    """Capa da grade: verde suave (Reel de 07/01) ou tinta (Reel publicado em 14/12/2026, pela regra das capas)."""
    escuro = fundo == "tinta"
    tit, dest = ("#fff", A.MENTA) if escuro else (A.INK, A.BRAND_DEEP)
    corpo = f"""{K.logo(fundo)}
  <div class="eyebrow" style="position:absolute;left:90px;top:430px">Novo no timtimcash</div>
  <div class="h1" style="position:absolute;left:90px;top:494px;width:900px;font-size:132px;line-height:.96;color:{tit}">A fatura do cartão, em PDF.</div>
  <div style="position:absolute;left:90px;top:900px;width:300px;height:370px;filter:drop-shadow(0 26px 40px rgba(15,20,16,{.5 if escuro else .18}))">{ICO_PDF}</div>
  <div style="position:absolute;left:470px;top:1000px;width:520px;font-size:64px;line-height:1.08;font-weight:700;letter-spacing:-.04em;color:{dest}">De qualquer banco, com categoria.</div>"""
    return K.pagina_capa(corpo, "", fundo=fundo)


HTML = C.pagina(CORPO, CSS, JS)

if __name__ == "__main__":
    if os.environ.get("SO_CAPA"):                    # SO_CAPA=tinta python3 fatura_pdf.py  grava só a capa, em saida/<pasta>-capa-<fundo>/
        K.executar(HTML, 0.2, SAIDA + "-capa-" + os.environ["SO_CAPA"], TRAB + "-capa", capa_html=capa(os.environ["SO_CAPA"]))
        sys.exit(0)
    K.executar(HTML, DUR, SAIDA, TRAB, capa_html=capa())
    if not os.environ.get("REEL_PREVIA"):
        notas = [(e + .25, n) for e, n in zip([T1[0], T2[0], T3[0], TROCA, T4[0]], [72, 76, 79, 81, 84])]
        wav = trilha(DUR, H_SAI, [T1[0], T2[0], T3[0], T4[0], FIM], FIM, 20261214, os.path.join(TRAB, "trilha.wav"), notas, 2, 112)
        video = os.path.join(SAIDA, "reel.mp4"); final = os.path.join(SAIDA, "video.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{DUR:.3f}", "-movflags", "+faststart",
                        "-use_editlist", "0", final], check=True)
        os.replace(final, video)
        print("pronto", video, flush=True)
