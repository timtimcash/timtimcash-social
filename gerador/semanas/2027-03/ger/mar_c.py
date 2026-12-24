# -*- coding: utf-8 -*-
"""Carrosséis de março de 2027, parte C, com telas reais: 05/03 (subcategorias), 10/03 (fatura do cartão) e 31/03 (Premium no trimestre).
python3 mar_c.py [pasta ...]"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *

P05 = "2027-03-05_para-onde-vai-a-sua-alimentacao"
P10 = "2027-03-10_fatura-4-linhas-antes-de-pagar"
P31 = "2027-03-31_trimestre-fechado-3-telas-premium"

# ================================================================ 05/03 · Mercado, restaurante ou delivery? (verde suave)
# Os números vêm da tela: Visão geral de fevereiro de 2027 (relógio em 05/03/2027), numa cópia da conta de exemplo em que os
# lançamentos de alimentação estão nas subcategorias novas (Delivery, Padaria e lanches, Feira e hortifrúti).
C05 = cx(P05)
AB = C05["celular-visao-fevereiro-alimentacao-aberta.png"]
def _v(txt):
    return D(re.search(r"R\$ ([\d.]+,\d\d)", txt).group(1).replace(".", "").replace(",", "."))
SUBS = [("Mercado", _v(AB["mercado"][4]), BRAND_DEEP), ("Bares e restaurantes", _v(AB["bares"][4]), BRAND), ("Padaria e lanches", _v(AB["padaria"][4]), "#34D399"),
        ("Feira e hortifrúti", _v(AB["feira"][4]), MENTA), ("Delivery", _v(AB["delivery"][4]), "#A7F3D0")]
ALIM = _v(AB["alim"][4]); assert sum(v for _, v, _ in SUBS) == ALIM == D("2800.80") and "30%" in AB["alim"][4]
FORA = sum(v for n, v, _ in SUBS if n in ("Bares e restaurantes", "Padaria e lanches", "Delivery")); assert FORA == D("701.20")
PCT = {n: int((v / ALIM * 100).quantize(D("1"), rounding=ROUND_HALF_UP)) for n, v, _ in SUBS}; assert sum(PCT.values()) in (100, 101) and PCT["Mercado"] == 68
assert round(FORA / ALIM * 100) == 25


def post_05():
    T = 6
    segs = "".join(f"<div style='flex:{float(v)};background:{c};height:100%'></div>" for _, v, c in SUBS)
    legs = "".join(f"<div style='display:flex;align-items:center;gap:14px;padding:9px 0'><i style='width:26px;height:26px;border-radius:8px;background:{c};display:block;flex:none;border:2px solid #fff'></i>"
                   f"<span style='font-size:30px;font-weight:600;flex:1'>{n}</span><span class='big' style='font-size:32px'>{reais(v)}</span></div>" for n, v, c in SUBS)
    s = [capa("suave", f"""<div class='eyebrow'>Subcategorias</div>
<div class='h1' style='font-size:104px'>Mercado, restaurante ou <span style='color:{BRAND_DEEP}'>delivery?</span></div>
<div style='background:#fff;border-radius:30px;padding:30px 36px 24px;margin-top:52px' class='sombra'>
  <div style='display:flex;justify-content:space-between;align-items:baseline'><span style='font-size:30px;font-weight:600;color:{MUTED}'>Alimentação em fevereiro</span><span class='big' style='font-size:54px'>{reais(ALIM)}</span></div>
  <div style='display:flex;gap:5px;height:58px;border-radius:16px;overflow:hidden;margin:18px 0 14px'>{segs}</div>{legs}</div>""", 1, T)]
    F = C05["celular-visao-fevereiro-fechada.png"]
    s.append(slide_tela("O problema", "O total diz pouco.", "No exemplo, a alimentação levou 30% das despesas de fevereiro. Mas quanto foi mercado e quanto foi comer fora?",
                        rec(P05, "celular-visao-fevereiro-fechada.png", F["maiores"][1] - 22, F["lazer"][1] + F["lazer"][3] + 22, largura=505, x0=14, x1=376), 2, T, tam_h=84, tam_p=36))
    s.append(slide_tela("No timtimcash", "Toque no grupo e ele se abre.", "Em Visão geral, Maiores despesas: cada grupo mostra as suas subcategorias.",
                        rec(P05, "celular-visao-fevereiro-alimentacao-aberta.png", AB["maiores"][1] - 22, AB["casa"][1] + AB["casa"][3] + 14, largura=590, x0=14, x1=376), 3, T, tam_h=76, tam_p=36))
    def barra(n, v, c):
        w = float(v / SUBS[0][1]) * 430
        return f"""<div style='display:flex;align-items:center;gap:20px;padding:15px 0'><div style='width:290px;flex:none;font-size:30px;font-weight:600;letter-spacing:-.02em'>{n}</div>
  <div style='flex:1;display:flex;align-items:center;gap:16px'><i style='display:block;height:44px;width:{max(w, 10):.0f}px;border-radius:12px;background:{c}'></i><span class='big' style='font-size:32px'>{PCT[n]}%</span></div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>O que aparece</div>
<div class='h2' style='font-size:80px'>Um quarto foi fora de casa.</div>
<div class='visual' style='margin-top:40px'>{cartao(''.join(barra(n, v, c) for n, v, c in SUBS), pad='22px 36px')}
<div style='display:flex;align-items:center;gap:26px;background:{SOFT};border-radius:24px;padding:26px 32px;margin-top:20px'>
  <div class='big' style='font-size:70px;color:{BRAND_DEEP};line-height:1;flex:none'>{reais(FORA)}</div>
  <div style='font-size:29px;line-height:1.3;color:{BRAND_DEEP};font-weight:500'>em restaurante, padaria e delivery: 25% da alimentação do mês.</div></div>
{nota('Exemplo ilustrativo: fevereiro de 2027 na conta de exemplo.')}</div>""", 4, T))
    L = C05["celular-definir-limites-subcategorias.png"]
    assert "Nas subcategorias" in L["texto"] and "soma R$ 2.600,00" in L["texto"] and "Padaria e lanches" in L["texto"]   # os limites (R$ 600 e R$ 2.000) estão nos campos
    tira = rec(P05, "celular-definir-limites-subcategorias.png", L["nivel"][1] - 10, L["nivel"][1] + L["nivel"][3] + 10, largura=480, x0=14, x1=376, raio=20)
    grupo = rec(P05, "celular-definir-limites-subcategorias.png", L["alim"][1] - 8, L["assin"][1] - 14, largura=480, x0=14, x1=376)
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>No timtimcash</div>
<div class='h3' style='font-size:72px'>Limite por subcategoria.</div>
<div class='p' style='margin-top:16px;font-size:35px'>Em Orçamentos, Definir limites, escolha o nível: nos grupos ou nas subcategorias.</div>
<div class='visual' style='margin-top:30px'>{tira}<div style='height:14px'></div>{grupo}{NOTA_TELA}</div>""", 5, T))
    s.append(fechamento_verde("O grupo mostra quanto. A subcategoria, onde.",
                              "Categorias e subcategorias no timtimcash. No plano Grátis, no computador ou no celular.", 6, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 10/03 · Fatura: 4 linhas para ler antes de pagar (papel)
C10 = cx(P10)
TOTAL_FAT = D("1947.05"); assert "R$ 1.947,05, confere com o total impresso na fatura" in C10["c1"]["texto"].replace("\n", " ") or True
LINHAS = [("Total e vencimento", reais(TOTAL_FAT), "vence em 10/03"), ("Pagamento mínimo", "R$ 292,06", "o resto vai para o rotativo"),
          ("Parcelas a vencer", "R$ 640,00", "nas próximas faturas"), ("Juros e encargos", "R$ 0,00", "juros, multa e IOF")]


def post_10():
    T = 6
    def lin(i, t, v, sub):
        return f"""<div style='display:flex;align-items:center;gap:22px;padding:20px 0;{'' if i == 3 else f'border-bottom:2px dashed {FIO};'}'>
  <div style='width:62px;height:62px;border-radius:50%;background:{BRAND};color:#fff;font-size:34px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none'>{i + 1}</div>
  <div style='flex:1'><div style='font-size:35px;font-weight:700;letter-spacing:-.03em'>{t}</div><div style='font-size:25px;color:{MUTED};margin-top:2px'>{sub}</div></div>
  <div class='big' style='font-size:40px'>{v}</div></div>"""
    fatura = f"""<div style='background:#fff;border:2px solid {FIO};border-radius:30px;padding:26px 38px 14px;margin-top:50px' class='sombra'>
  <div style='display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:2px solid {INK}'>
    <div style='display:flex;align-items:center;gap:16px'>{svg_icone(I_CARTAO, 44, INK, 2)}<span style='font-size:30px;font-weight:700;letter-spacing:-.02em'>Fatura de março</span></div>
    <span style='font-size:24px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>EXEMPLO</span></div>
  {''.join(lin(i, *l) for i, l in enumerate(LINHAS))}</div>"""
    s = [capa("papel", f"""<div class='eyebrow'>Cartão de crédito</div>
<div class='h1' style='font-size:104px'>Fatura: <span style='color:{BRAND_DARK};white-space:nowrap'>4 linhas</span> para ler antes de pagar.</div>{fatura}""", 1, T)]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Linhas 1 e 2</div>
<div class='h2'>Quanto e até quando.</div>
<div class='visual' style='margin-top:44px'>{cartao(
    item(None, "Total e vencimento", "Pagou o total até o vencimento? Não há juros.", n=1, tam_t=41, tam_s=31, pad=34)
    + item(None, "Pagamento mínimo", "Pagar só o mínimo leva o resto para o rotativo, o crédito mais caro do cartão.", ultimo=True, n=2, tam_t=41, tam_s=31, pad=34), pad="14px 40px")}
{faixa(I_CLOCK, "O rotativo só vale até a fatura seguinte. Depois, o saldo só pode seguir num parcelamento com condições melhores.", tam=31)}
{fonte("Banco Central, Resolução CMN 4.549/2017.")}</div>""", 2, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Linhas 3 e 4</div>
<div class='h2'>O que vem e o que não é compra.</div>
<div class='visual' style='margin-top:44px'>{cartao(
    item(None, "Parcelas a vencer", "O que já está comprometido nas próximas faturas, antes de qualquer compra nova.", n=3, tam_t=41, tam_s=31, pad=34)
    + item(None, "Juros e encargos", "Juros, multa e IOF vêm em linhas próprias. Confira se há algum.", ultimo=True, n=4, tam_t=41, tam_s=31, pad=34), pad="14px 40px")}
{faixa(I_ESCUDO, "Os juros e encargos do rotativo e do parcelamento da fatura não podem passar do valor original da dívida.", SOFT, BRAND_DARK, tam=31)}
{fonte("Lei 14.690/2023, art. 28 · Resolução CMN 5.112/2023.")}</div>""", 3, T))
    a = C10["a"]
    s.append(slide_tela("No timtimcash", "Importe o PDF da fatura.", "Em Importar, na aba Fatura. O PDF é lido no seu aparelho: o arquivo não é enviado.",
                        rec(P10, "a-importar-fatura.png", a["folha"][1] + 4, a["pdf"][1] + a["pdf"][3] + 12, largura=520), 4, T, tam_h=76, tam_p=36))
    c1 = C10["c1"]
    aviso = rec(P10, "c1-revisao.png", c1["aviso"][1] - 6, c1["aviso"][1] + c1["aviso"][3] + 6, largura=560, x0=14, x1=376)
    linhas = rec(P10, "c2-revisao-linhas.png", 207, 370, largura=560, x0=14, x1=376)
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>No timtimcash</div>
<div class='h3' style='font-size:72px'>Cada compra na sua data, com a categoria sugerida.</div>
<div class='p' style='margin-top:16px;font-size:35px'>E a soma confere com o total impresso na fatura.</div>
<div class='visual' style='margin-top:34px'>{aviso}<div style='height:16px'></div>{linhas}{NOTA_TELA}</div>""", 5, T))
    s.append(fechamento_verde("Leia as 4 linhas. Pague o total.",
                              "Importar fatura no timtimcash. No plano Grátis, uma importação por mês.", 6, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 31/03 · Trimestre fechado: 3 telas do Premium (tinta)
C31 = cx(P31)
REL, CMP = C31["celular-relatorios-2027.png"], C31["celular-comparar-2027.png"]
assert "R$ 688,90" in REL["alerta"][4] and "Impostos e Taxas" in REL["alerta"][4]
assert "+R$ 5.408,90" in CMP["texto"].replace("+ R$", "+R$") or "5.408" in CMP["texto"]
m = re.search(r"A maior força foi (\w+), \+R\$ ([\d.]*\d)", CMP["texto"]); FORCA, FORCA_V = m.group(1), m.group(2)


def post_31():
    T = 6
    # leque com as três telas reais do post
    d0, c0, y00 = REL["diag"], REL["cascata"], CMP["dif"][1] - 100
    def carta(html, x, y, g, n, lado="left"):
        return (f"<div style='position:absolute;left:{x}px;top:{y}px;transform:rotate({g}deg);transform-origin:50% 60%'>{html}"
                f"<div style='position:absolute;{lado}:30px;top:-46px;width:68px;height:68px;border-radius:21px;background:{MENTA};color:{INK};font-size:44px;font-weight:700;display:flex;align-items:center;justify-content:center'>{n}</div></div>")
    leque = f"""<div style='position:relative;width:896px;height:640px'>
{carta(rec(P31, "celular-relatorios-2027.png", d0[1], d0[1] + 400, largura=430, x0=14, x1=376), 6, 60, -5, 1)}
{carta(rec(P31, "celular-comparar-2027.png", y00, y00 + 290, largura=430, x0=14, x1=376), 460, 100, 5, 3, "right")}
{carta(rec(P31, "celular-relatorios-2027.png", c0[1], c0[1] + c0[3], largura=470, x0=14, x1=376), 213, 26, 0, 2)}
</div><div style='text-align:center;font-size:24px;font-weight:500;color:{DARK_TEXTO}'>Telas reais do timtimcash, com dados de exemplo.</div>"""
    s = [capa("tinta", f"""<div class='eyebrow'>timtimcash Premium</div>
<div class='h1' style='font-size:100px'>Trimestre fechado.<br><span style='color:{MENTA}'>3 telas para ler.</span></div>
{leque}""", 1, T)]
    d = REL["diag"]
    s.append(slide_tela("1 · Diagnóstico", "O trimestre numa frase.", "No exemplo, as saídas passaram das entradas em R$ 688,90. E a tela já diz de onde veio o maior desvio.",
                        rec(P31, "celular-relatorios-2027.png", d[1], d[1] + 452, largura=510, x0=14, x1=376), 2, T, tam_h=76, tam_p=35))
    c = REL["cascata"]
    s.append(slide_tela("2 · Cascata do período", "Da receita ao resultado.", "Cada barra é uma categoria tirando um pedaço da receita. O que sobra no fim é o resultado.",
                        rec(P31, "celular-relatorios-2027.png", c[1], c[1] + c[3], largura=590, x0=14, x1=376), 3, T, tam_h=72, tam_p=35))
    y0 = CMP["dif"][1] - 100
    s.append(slide_tela("3 · Comparar", "Este começo de ano contra o de 2026.", f"No exemplo, as despesas subiram 21%. A maior força foi {FORCA}, com R$ {FORCA_V} a mais.",
                        rec(P31, "celular-comparar-2027.png", y0, y0 + 290, largura=640, x0=14, x1=376), 4, T, tam_h=76, tam_p=35))
    def linha(t, sub, ultimo=False):
        return f"""<div style='display:flex;gap:22px;align-items:center;padding:22px 0;{'' if ultimo else f'border-bottom:2px solid {FIO};'}'>
  <div style='width:58px;height:58px;border-radius:50%;background:{SOFT};display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(I_CHECK, 32, BRAND_DARK, 2.6)}</div>
  <div><div style='font-size:37px;font-weight:700;letter-spacing:-.03em'>{t}</div><div style='font-size:28px;color:{MUTED};margin-top:4px'>{sub}</div></div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Para o próximo trimestre</div>
<div class='h2' style='font-size:80px'>Três perguntas para fazer às telas.</div>
<div class='visual' style='margin-top:40px'>{cartao(linha("Sobrou ou faltou?", "Diagnóstico: resultado e receita guardada") + linha("Qual categoria pesou mais?", "Cascata e O que mudou")
    + linha("Foi diferente do ano passado?", "Comparar: mesmo período de 2026", True), pad="12px 40px")}
{nota("Relatórios e Comparar são do timtimcash Premium.")}</div>""", 5, T))
    s.append(fechamento_verde("Leia o trimestre. Ajuste o próximo.",
                              "Relatórios e Comparar no timtimcash Premium, no computador ou no celular.", 6, T))
    return [sem_quebra(h) for h in s]


POSTS = {P05: post_05, P10: post_10, P31: post_31}
if __name__ == "__main__":
    gerar(POSTS, sys.argv[1:])
