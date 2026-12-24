# -*- coding: utf-8 -*-
"""Carrosséis de abril de 2027, parte C, com telas reais: 03/04 (lá fora ou CDI), 18/04 (salário e inflação),
22/04 (timtimcash Premium) e 26/04 (Dia das Mães).
python3 abr_c.py [pasta ...]"""
import sys, os, re, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *

P03 = "2027-04-03_la-fora-ou-cdi-quem-ganhou"
P18 = "2027-04-18_seu-salario-acompanhou-a-inflacao"
P22 = "2027-04-22_timtimcash-premium-o-que-entra"
P26 = "2027-04-26_dia-das-maes-o-teto-antes-da-loja"
it = lambda ip, t, s_, n=None, ult=False, tt=41, ts=31, pad=30: item(ip, t, s_, ultimo=ult, n=n, tam_t=tt, tam_s=ts, pad=pad)


# ================================================================ 03/04 · Lá fora ou CDI: quem ganhou? (verde)
# Os números vêm da tela: Remessas ao exterior, painel Contra o CDI, na conta de exemplo (relógio em 03/04/2027).
# PROVISÓRIO: o fator do CDI da janela (12/07/2023 a 31/03/2027) usa o CDI acumulado até 14/12/2026. Refazer em abril de 2027.
C03 = cx(P03)["celular-remessas-contra-o-cdi.png"]
assert "14,9%" in C03["voce_usd"][4] and "+US$ 1.540,00" in C03["voce_usd"][4]
assert "35,9%" in C03["voce_brl"][4] and "+R$ 18.353,27" in C03["voce_brl"][4]
assert "51,9%" in C03["cdi"][4] and "+R$ 27.060,40" in C03["cdi"][4]
assert "o CDI teria rendido R$ 8.707,13 a mais" in C03["frase"][4] and "De 12/07/2023 a 31/03/2027" in C03["periodo"][4]
assert "US$ 12.000,00" in C03["texto"] and "3 remessas · desde jul/23" in C03["texto"]


def post_03():
    T = 7
    def barra(rot, largura, valor, cor, tracejada=False):
        b = (f"<div style='height:50px;width:{largura}%;border-radius:14px;border:3px dashed {CINZA_ESCURO}'></div>" if tracejada
             else f"<div style='height:50px;width:{largura}%;border-radius:14px;background:{cor}'></div>")
        return f"""<div style='padding:14px 0'><div style='display:flex;justify-content:space-between;align-items:baseline'>
  <span style='font-size:31px;font-weight:600;color:{INK}'>{rot}</span><span class='big' style='font-size:46px;color:{INK}'>{valor}</span></div>
  <div style='margin-top:10px'>{b}</div></div>"""
    s = [capa("verde", f"""<div class='eyebrow'>Investimento no exterior</div>
<div class='h1' style='font-size:112px'>Lá fora ou CDI: <span style='color:{SOFT}'>quem ganhou?</span></div>
<div style='background:#fff;border-radius:30px;padding:22px 38px 26px;margin-top:52px' class='sombra'>
  {barra('Lá fora, em reais', 62, '35,9%', BRAND)}{barra('CDI, no mesmo prazo', 88, '?', '', True)}
  <div style='font-size:24px;color:{MUTED};margin-top:6px'>Exemplo: de julho de 2023 a março de 2027.</div></div>""", 1, T)]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Antes de comparar</div>
<div class='h2'>3 cuidados para a conta ser justa.</div>
<div class='visual' style='margin-top:40px'>{cartao(
    it(None, "A mesma moeda", "O CDI rende em reais. Compare com o seu retorno em reais, não em dólar.", 1)
    + it(None, "O mesmo prazo", "Da data de cada remessa até hoje, e não o ano fechado.", 2)
    + it(None, "O mesmo capital", "O CDI aplicado sobre o mesmo dinheiro, nas mesmas datas.", 3, True), pad="10px 40px")}</div>""", 2, T))
    def num(v, rot, din, cor):
        return f"""<div style='flex:1;background:#fff;border:2px solid {FIO};border-radius:28px;padding:30px 32px' class='sombra'>
  <div style='font-size:25px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>{rot}</div>
  <div class='big' style='font-size:104px;line-height:1;margin-top:12px;color:{cor}'>{v}</div>
  <div style='font-size:31px;font-weight:600;margin-top:12px;color:{INK}'>{din}</div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>O seu lado</div>
<div class='h2'>Lá fora, o retorno tem dois números.</div>
<div class='visual' style='margin-top:40px'><div style='display:flex;gap:20px'>{num('14,9%', 'EM DÓLAR', '+US$ 1.540,00', INK)}{num('35,9%', 'EM REAIS', '+R$ 18.353,27', BRAND_DARK)}</div>
{faixa(I_SETAS, "A diferença entre os dois é o câmbio do período. Para comparar com o CDI, vale o número em reais.", SOFT, BRAND_DARK, tam=31)}
{nota('Exemplo ilustrativo: US$ 12.000 enviados em 3 remessas, de julho de 2023 a março de 2027.')}</div>""", 3, T))
    y0, y1 = C03["cdi_t"][1] - 12, C03["frase"][1] + C03["frase"][3] + 12
    s.append(slide_tela("No timtimcash", "O painel Contra o CDI.", "Em Remessas ao exterior, o seu retorno em reais fica ao lado do CDI, no mesmo capital e no mesmo prazo.",
                        rec(P03, "celular-remessas-contra-o-cdi.png", y0, y1, largura=660, x0=14, x1=376), 4, T, tam_h=76, tam_p=35))
    def li(ip, txt, ult=False):
        return f"""<div style='display:flex;gap:22px;align-items:center;padding:22px 0;{'' if ult else f'border-bottom:2px solid {FIO};'}'>
  <div style='width:58px;height:58px;border-radius:50%;background:{SOFT};display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(ip, 32, BRAND_DARK, 2.4)}</div>
  <div style='font-size:32px;line-height:1.3;text-wrap:balance'>{txt}</div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Como ler o resultado</div>
<div class='h2'>No exemplo, o CDI rendeu mais.</div>
<div class='visual' style='margin-top:38px'>{cartao(f'''<div style='display:flex;align-items:center;gap:30px;padding-bottom:20px;border-bottom:2px solid {FIO}'>
  <div class='big' style='font-size:84px;line-height:1;flex:none'>R$ 8.707,13</div><div style='font-size:28px;line-height:1.3;color:{MUTED}'>a mais teria rendido o CDI, no mesmo capital e no mesmo prazo.</div></div>'''
    + li(I_CAL, "Vale para este período: de julho de 2023 a março de 2027.") + li(I_SETAS, "Muda com o câmbio, com as datas das remessas e com o prazo.", True), pad="30px 40px 8px")}
{faixa(I_ALERT, "Resultado passado não garante resultado futuro. A conta mostra o que aconteceu.", tam=30)}</div>""", 5, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Um detalhe</div>
<div class='h2'>Bruto ou líquido de IR?</div>
<div class='visual' style='margin-top:40px'>{cartao(
    it(I_GRAFICO, "Bruto", "Os dois lados antes do imposto.")
    + it(I_PERCENT, "Líquido de IR", "Desconta o imposto dos dois lados, como se você resgatasse tudo hoje.", ult=True), pad="10px 40px")}
{faixa(I_DOC, "Lá fora, 15% sobre o ganho em reais, com o câmbio dentro. No CDI, de 22,5% a 15%, conforme o prazo.", SOFT, BRAND_DARK, tam=30)}
{fonte("Lei 14.754/2023 · Lei 11.033/2004, art. 1º.")}</div>""", 6, T))
    s.append(fechamento_verde("A mesma moeda, o mesmo prazo, o mesmo capital.",
                              "Remessas ao exterior no timtimcash Premium, no computador ou no celular.", 7, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 18/04 · Seu salário acompanhou a inflação? (papel)
# Os números vêm da tela: Calculadoras, Corrigir valor (página pública), com os índices oficiais lidos em 15/12/2026.
C18 = cx(P18)["celular-calculadoras-salario.png"]
assert "26,38%" in C18["frase"][4] and "R$ 4.000,00 de jan/2022 valem R$ 5.055,08 em nov/2026" in C18["frase"][4]
assert "1,2637697" in C18["fator"][4] and "INPC | R$ 5.006,67 | +25,17%" in C18["texto"].replace("\n", " | ")
ANTES, HOJE_EX = D("4000"), D("4800"); EMPATE = D("5055.08")
PERDA = (1 - HOJE_EX / EMPATE) * 100; assert D("5.0") <= PERDA < D("5.1") and (HOJE_EX / ANTES - 1) * 100 == 20


def post_18():
    T = 6
    def lado(rot, v, sub, forte=False):
        return f"""<div style='flex:1'><div style='font-size:24px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>{rot}</div>
  <div class='big' style='font-size:{66 if forte else 58}px;line-height:1.05;margin-top:10px;color:{BRAND_DARK if forte else INK};white-space:nowrap'>{v}</div>
  <div style='font-size:26px;color:{MUTED};margin-top:8px'>{sub}</div></div>"""
    s = [capa("papel", f"""<div class='eyebrow'>Salário e inflação</div>
<div class='h1' style='font-size:112px'>Seu salário acompanhou a <span style='color:{BRAND_DARK}'>inflação?</span></div>
<div style='background:#fff;border:2px solid {FIO};border-radius:30px;padding:34px 38px;margin-top:52px;display:flex;align-items:center;gap:22px' class='sombra'>
  {lado('JAN/2022', 'R$ 4.000', 'o salário de antes')}<div style='flex:none'>{svg_icone(I_SETA_DIR, 54, BRAND, 2.4)}</div>{lado('NOV/2026', 'R$ 5.055', 'para comprar o mesmo', True)}</div>""", 1, T)]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>A conta</div>
<div class='h2'>Corrija o salário antigo pela inflação.</div>
<div class='visual' style='margin-top:40px'>{cartao(f'''<div style='display:flex;align-items:center;gap:32px'><div class='big' style='font-size:124px;line-height:.95;color:{BRAND_DARK};flex:none'>26,38%</div>
  <div style='font-size:30px;line-height:1.3;color:{MUTED}'>foi a inflação, pelo IPCA, de janeiro de 2022 a novembro de 2026.</div></div>''', pad='36px 40px')}
{faixa(I_NOTAS, "Quem ganhava R$ 4.000,00 em janeiro de 2022 precisa de R$ 5.055,08 para comprar o mesmo.", SOFT, BRAND_DARK, tam=32)}
{fonte("IBGE, IPCA (série 433 do Banco Central).")}</div>""", 2, T))
    y0, y1 = C18["resultado"][1] - 24, C18["fator"][1] + C18["fator"][3] + 20
    s.append(slide_tela("No timtimcash", "Faça com o seu número.", "Em Calculadoras, Corrigir valor: digite o salário antigo, escolha o IPCA e o mês de partida.",
                        rec(P18, "celular-calculadoras-salario.png", y0, y1, largura=560, x0=14, x1=376), 3, T, tam_h=76, tam_p=35, mt=28))
    def faixa3(cor, fundo, ip, t, sub, ult=False):
        return f"""<div style='display:flex;gap:24px;align-items:center;padding:22px 0;{'' if ult else f'border-bottom:2px solid {FIO};'}'>
  <div style='width:68px;height:68px;border-radius:20px;background:{fundo};display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(ip, 38, cor, 2.4)}</div>
  <div><div style='font-size:36px;font-weight:700;letter-spacing:-.03em'>{t}</div><div style='font-size:29px;color:{MUTED};margin-top:4px'>{sub}</div></div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Compare com o salário de hoje</div>
<div class='h2'>Três respostas possíveis.</div>
<div class='visual' style='margin-top:36px'>{cartao(
    faixa3(BRAND_DARK, SOFT, I_ALTA, "Acima do valor corrigido", "Ganhou da inflação: compra mais do que antes.")
    + faixa3(MUTED, CINZA_CLARO, I_SETAS, "Igual ao valor corrigido", "Empatou: compra o mesmo.")
    + faixa3(CORAL_FORTE, CORAL_PALIDO, I_QUEDA, "Abaixo do valor corrigido", "Compra menos do que antes, mesmo com aumento.", True), pad="10px 40px")}
{faixa(I_NOTAS, "No exemplo: de R$ 4.000 para R$ 4.800, o aumento foi de 20%. Mas o salário compra 5% a menos.", tam=30)}</div>""", 4, T))
    ya = C18["cdi"][1] + 2 * C18["cdi"][3] - 6; yb = C18["cdi"][1] + 4 * C18["cdi"][3] + 2
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Qual índice usar</div>
<div class='h2'>IPCA ou INPC?</div>
<div class='visual' style='margin-top:36px'>{cartao(
    it(None, "IPCA", "Famílias com renda de 1 a 40 salários mínimos. É a inflação oficial do país.", "A", tt=40, ts=30, pad=24)
    + it(None, "INPC", "Famílias com renda de 1 a 5 salários mínimos.", "B", True, tt=40, ts=30, pad=24), pad="8px 40px")}
<div style='height:20px'></div>{rec(P18, "celular-calculadoras-salario.png", ya, yb, largura=720, x0=14, x1=376, raio=20)}{NOTA_TELA}
{fonte("IBGE.")}</div>""", 5, T))
    s.append(fechamento_verde("Aumento no papel não é aumento no mercado.",
                              "Calculadoras do timtimcash. Grátis e sem cadastro.", 6, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 22/04 · timtimcash Premium: o que entra no plano (tinta)
# Cinco telas do Premium, uma por slide, e o preço no fim. Tudo da conta de exemplo no build 2026-12-14.4, com o relógio em 22/04/2027:
# Relatórios de março de 2027, Comparar (abril contra março, até o dia 22), Simulação futura (Cenário base, 1 ano), Remessas e Inflação pessoal.
# A tela Planos é da mesma conta no plano Grátis. PROVISÓRIO: a Inflação pessoal usa o IPCA até novembro de 2026 e as Remessas, o câmbio de 15/12/2026.
C22T = cx(P22)
C22 = C22T["celular-planos.png"]
_t22 = C22["texto"].replace("\n", " ")
for _f in ("R$ 14,90", "R$ 149", "R$ 12,42 por mês", "Desista em até 7 dias e receba tudo de volta", "Inflação pessoal, ao lado do IPCA", "Simulação futura", "Orçamentos e metas sem limite",
           "Remessas ao exterior, com TIR", "Aviso por e-mail dos vencimentos", "Relatórios, Comparar, Resultado (DRE) e Diagnóstico"):
    assert _f in _t22, _f
REL22, CMP22, SIM22, REM22, INF22 = (C22T["celular-" + n + ".png"] for n in ("relatorios-marco", "comparar", "simulacao", "remessas", "inflacao"))
_l = lambda c: c["texto"].replace("\n", " | ")
assert "Transporte | média R$ 1.184,95 · agora R$ 1.644,00 | +R$ 459,05" in _l(REL22) and "Diagnóstico de março 2027" in _l(REL22)
assert "Compras é a maior força do período: puxou R$ 289,90 para baixo" in _l(CMP22) and "abr/27 até dia 22 contra mar/27 até dia 22" in _l(CMP22)
assert "Saldo em mar/28 | R$40.340 | +R$ 2.180 por mês · 12 meses" in _l(SIM22)
assert "US$13.540 na carteira hoje" in _l(REM22) and "+12,8% em US$" in _l(REM22) and "+30,6% em R$" in _l(REM22)
assert [k[0].split(" | ")[1] for k in INF22["kpi"][:3]] == ["5,17%", "+0,35 ponto", "4,82%"]


def post_22():
    T = 8
    def chip(ip, nome):
        return f"""<div style='background:{TINTA_2};border:2px solid {TINTA_FIO};border-radius:24px;padding:22px 24px;display:flex;align-items:center;gap:18px'>
  <div style='width:56px;height:56px;border-radius:16px;background:#13261C;display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(ip, 32, MENTA, 2)}</div>
  <span style='font-size:31px;font-weight:700;letter-spacing:-.03em;color:#fff;line-height:1.15'>{nome}</span></div>"""
    # mosaico com quatro telas reais do post
    a_, b_, c_, k_ = REL22["mudou"], SIM22["painel"], REM22["topo"], INF22["kpi"]
    quadro = lambda html, x, y: f"<div style='position:absolute;left:{x}px;top:{y}px'>{html}</div>"
    mosaico = f"""<div style='position:relative;width:896px;height:652px'>
{quadro(rec(P22, "celular-simulacao.png", b_[1], b_[1] + 252, largura=438, x0=14, x1=376), 0, 0)}
{quadro(rec(P22, "celular-remessas.png", c_[1] + 53, c_[1] + 53 + 168, largura=438, x0=14, x1=376), 458, 0)}
{quadro(rec(P22, "celular-inflacao.png", k_[0][2] - 10, k_[2][2] + k_[2][4] + 10, largura=438, x0=14, x1=376), 0, 325)}
{quadro(rec(P22, "celular-relatorios-marco.png", a_[1], a_[1] + 346, largura=438, x0=14, x1=376), 458, 230)}
</div><div style='text-align:center;font-size:24px;font-weight:500;color:{DARK_TEXTO}'>Telas reais do timtimcash, com dados de exemplo.</div>"""
    s = [capa("tinta", f"""<div class='eyebrow'>timtimcash Premium</div>
<div class='h1' style='font-size:118px'>O que entra <span style='color:{MENTA}'>no plano.</span></div>
{mosaico}""", 1, T)]
    m = REL22["mudou"]
    s.append(slide_tela("1 · Relatórios e Diagnóstico", "O que mudou no mês.", "Os maiores desvios em relação à sua média de 12 meses. No exemplo, o transporte de março ficou R$ 459,05 acima.",
                        rec(P22, "celular-relatorios-marco.png", m[1], m[1] + m[3], largura=630, x0=14, x1=376), 2, T, tam_h=76, tam_p=34, mt=28))
    pt = CMP22["ponte"]
    s.append(slide_tela("2 · Comparar", "O que causou a diferença.", "A Ponte de variação vai de um mês ao outro. No exemplo, as compras puxaram R$ 289,90 para baixo.",
                        rec(P22, "celular-comparar.png", pt[1], CMP22["eixo"][1] - 8, largura=570, x0=14, x1=376), 3, T, tam_h=76, tam_p=34, mt=28))
    pn, g = SIM22["painel"], SIM22["grafico"]
    s.append(slide_tela("3 · Simulação futura", "O saldo daqui a um ano.", "Um cenário com as suas receitas e despesas de cada mês. No exemplo, R$ 40.340 em março de 2028.",
                        rec(P22, "celular-simulacao.png", pn[1], g[1] + g[3] + 14, largura=600, x0=14, x1=376), 4, T, tam_h=76, tam_p=34, mt=28))
    tp = REM22["topo"]
    s.append(slide_tela("4 · Remessas ao exterior", "O retorno em dólar e em reais.", "Quanto rendeu o que você investe lá fora, na moeda e em reais, com o câmbio de hoje.",
                        rec(P22, "celular-remessas.png", tp[1], tp[1] + 258, largura=680, x0=14, x1=376), 5, T, tam_h=76, tam_p=34, mt=30))
    k = INF22["kpi"]
    s.append(slide_tela("5 · Inflação pessoal", "A sua inflação, ao lado do IPCA.", "O site pesa os índices do IBGE pelos seus gastos. No exemplo, 5,17% em 12 meses, contra 4,82% do IPCA.",
                        rec(P22, "celular-inflacao.png", k[0][2] - 10, k[2][2] + k[2][4] + 10, largura=700, x0=14, x1=376), 6, T, tam_h=76, tam_p=34))
    p = C22["premium"]
    s.append(slide_tela("O preço", "R$ 14,90 por mês.", "Ou R$ 149 por ano, o que dá R$ 12,42 por mês. Desista em até 7 dias e receba tudo de volta.",
                        rec(P22, "celular-planos.png", p[1], C22["mensal"][1] + C22["mensal"][3] + 16, largura=640, x0=14, x1=376), 7, T, tam_h=88, tam_p=35,
                        extra_nota=nota("E mais: Resultado (DRE), aviso por e-mail dos vencimentos e orçamentos, metas e importações sem limite.", centro=True)))
    s.append(fechamento_verde("Comece no Grátis. Assine se fizer sentido.",
                              "timtimcash Premium: R$ 14,90 por mês ou R$ 149 por ano.", 8, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 26/04 · Dia das Mães: o teto antes da loja (verde)
C26 = cx(P26)["celular-definir-limites-presentes.png"]
assert C26["campo_valor"] == "R$ 300,00" and "Presentes e doações" in C26["linha"][4] and C26["busca"][4] == "Presentes"
TETO, NPARC = D("300"), 3; PARC = TETO / NPARC; assert PARC == 100
DATAS = [(datetime.date(2027, 5, 9), "Dia das Mães", "2º domingo de maio"), (datetime.date(2027, 6, 12), "Dia dos Namorados", ""),
         (datetime.date(2027, 8, 8), "Dia dos Pais", "2º domingo de agosto"), (datetime.date(2027, 10, 12), "Dia das Crianças", ""), (datetime.date(2027, 12, 25), "Natal", "")]
SEMANA = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
assert [d.weekday() for d, _, _ in DATAS] == [6, 5, 6, 1, 5]
assert datetime.date(2027, 5, 2).weekday() == 6 and datetime.date(2027, 8, 1).weekday() == 6      # 1º domingo de maio e de agosto


def post_26():
    T = 6
    s = [capa("verde", f"""<div class='eyebrow'>Dia das Mães · 09/05</div>
<div class='h1' style='font-size:124px'>O teto antes <span style='color:{SOFT}'>da loja.</span></div>
<div style='background:#fff;border-radius:30px;padding:28px 38px 30px;margin-top:54px' class='sombra'>
  <div style='display:flex;justify-content:space-between;align-items:center;padding-bottom:18px;border-bottom:2px dashed {FIO}'>
    <div style='display:flex;align-items:center;gap:16px'>{svg_icone(I_PRESENTE, 44, INK, 2)}<span style='font-size:31px;font-weight:700;letter-spacing:-.02em;color:{INK}'>Presente do Dia das Mães</span></div>
    <span style='font-size:24px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>EXEMPLO</span></div>
  <div style='display:flex;align-items:flex-end;justify-content:space-between;margin-top:22px'>
    <div><div style='font-size:24px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>TETO</div><div class='big' style='font-size:100px;line-height:1;margin-top:8px;color:{BRAND_DARK}'>{reais(TETO)}</div></div>
    <div style='text-align:right;font-size:28px;line-height:1.3;color:{MUTED}'>à vista ou<br><b style='color:{INK};font-weight:700'>{NPARC} x {reais(PARC)}</b></div></div></div>""", 1, T)]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Antes de sair de casa</div>
<div class='h2'>3 passos, 5 minutos.</div>
<div class='visual' style='margin-top:40px'>{cartao(
    it(None, "Veja o que sobra no mês", "As receitas de maio menos as contas que já vencem.", 1)
    + it(None, "Defina o teto do presente", "Um número só, decidido antes da vitrine.", 2)
    + it(None, "Escolha como pagar", "À vista ou em quantas vezes. Parcela também é conta do mês.", 3, True), pad="10px 40px")}</div>""", 2, T))
    y0, y1 = C26["busca"][1] - 14, C26["linha"][1] + C26["linha"][3] + 6
    s.append(slide_tela("No timtimcash", "O teto vira limite.", "Em Orçamentos, Definir orçamentos: procure Presentes e doações e digite o valor. A barra mostra quando o gasto chega perto do limite.",
                        rec(P26, "celular-definir-limites-presentes.png", y0, y1, largura=720, x0=1, x1=389), 3, T, tam_h=84, tam_p=35))
    def parc(n):
        return f"""<div style='flex:1;background:#fff;border:2px solid {FIO};border-radius:26px;padding:26px 12px;text-align:center' class='sombra'>
  <div style='font-size:25px;font-weight:700;letter-spacing:.08em;color:{MUTED}'>{n}ª FATURA</div><div class='big' style='font-size:46px;margin-top:10px;white-space:nowrap'>{reais(PARC)}</div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Se for parcelar</div>
<div class='h2'>O presente de maio continua nas faturas seguintes.</div>
<div class='visual' style='margin-top:38px'><div style='display:flex;gap:16px'>{parc(1)}{parc(2)}{parc(3)}</div>
{faixa(I_CAL, "Antes de parcelar, veja em Pendentes o que já vence nos próximos meses.", SOFT, BRAND_DARK, tam=32)}
{nota(f'Exemplo: presente de {reais(TETO)} em {NPARC} vezes sem juros.')}</div>""", 4, T))
    def dt(d, nome, regra, ult=False):
        return f"""<div style='display:flex;align-items:center;gap:26px;padding:17px 0;{'' if ult else f'border-bottom:2px solid {FIO};'}'>
  <div class='big' style='font-size:44px;width:150px;flex:none;color:{BRAND_DARK}'>{d.strftime('%d/%m')}</div>
  <div style='flex:1'><div style='font-size:35px;font-weight:700;letter-spacing:-.03em'>{nome}</div><div style='font-size:26px;color:{MUTED};margin-top:2px'>{SEMANA[d.weekday()]}{', ' + regra if regra else ''}</div></div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Para o resto do ano</div>
<div class='h2'>As 5 datas de presente de 2027.</div>
<div class='visual' style='margin-top:34px'>{cartao(''.join(dt(d, n, r, i == 4) for i, (d, n, r) in enumerate(DATAS)), pad='10px 40px')}
{nota('Com as datas na mão, o teto de cada uma cabe no orçamento do ano.')}</div>""", 5, T))
    s.append(fechamento_verde("Primeiro o teto. Depois a loja.",
                              "Orçamentos no timtimcash. No plano Grátis, 3 limites e 3 metas.", 6, T))
    return [sem_quebra(h) for h in s]


POSTS = {P03: post_03, P18: post_18, P22: post_22, P26: post_26}
if __name__ == "__main__":
    gerar(POSTS, sys.argv[1:])
