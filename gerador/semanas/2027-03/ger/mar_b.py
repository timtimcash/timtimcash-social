# -*- coding: utf-8 -*-
"""Carrosséis de março de 2027, parte B: 21/03 (Qual dólar vai na declaração?) e 24/03 (Ganha até R$ 5 mil? O que muda no IR).
python3 mar_b.py [pasta ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *

P21 = "2027-03-21_qual-dolar-vai-na-declaracao"
P24 = "2027-03-24_ate-5-mil-o-que-muda-no-ir"

# ================================================================ 21/03 · Qual dólar vai na declaração? (tinta)
# Conferido de novo na fonte em 16/12/2026, a pedido do dono, no Perguntas e Respostas IRPF 2026 da Receita Federal:
# 469 e 645 (depósito não remunerado no exterior: saldo de 31/12 pela cotação de venda do Banco Central nessa data; variação cambial
# sem imposto se o depósito não é remunerado e o banco é reconhecido e autorizado no país), 479 (bem no exterior: dólar de venda na
# data da aquisição), 171 (demais rendimentos, como salário e aluguel: dólar de compra do último dia útil da 1ª quinzena do mês
# anterior ao recebimento; aplicações e depósitos: cotação de venda na data do fato gerador), 474, 639 e 640 (aplicações: a variação
# cambial do principal entra no ganho, tributado quando recebido); Lei 14.754/2023, arts. 2º (15%, § 3º), 3º e 15; IN RFB 2.180/2024,
# arts. 3º, 9º, 10 e 57; Lei 9.249/1995, art. 17.
CASOS = [("Saldo de conta lá fora", "venda", "de 31 de dezembro", I_BANCO),
         ("Bem comprado lá fora", "venda", "do dia da compra", I_CHAVE),
         ("Salário ou aluguel de fora", "compra", "do mês anterior", I_NOTAS),
         ("Rendimento de aplicação", "venda", "do dia em que recebeu", I_ALTA)]


def caso(n, titulo, tipo, quando, texto, extra, fonte_txt, T, idx, tam=84):
    cor = BRAND if tipo == "venda" else INK
    return slide("light", EXTRA + f"""
<div class='eyebrow'>Caso {n} de 4</div>
<div class='h2' style='font-size:{tam}px'>{titulo}</div>
<div class='visual' style='margin-top:44px'>
  <div class='card' style='overflow:hidden'>
    <div style='display:flex;align-items:stretch'>
      <div style='background:{cor};color:#fff;padding:34px 36px;width:396px;flex:none'>
        <div style='font-size:24px;font-weight:700;letter-spacing:.12em;opacity:1'>DÓLAR DE</div>
        <div style='font-size:88px;font-weight:700;letter-spacing:-.05em;line-height:1;margin-top:6px'>{tipo}</div>
        <div style='font-size:25px;font-weight:500;margin-top:14px'>PTAX do Banco Central</div></div>
      <div style='padding:34px 38px;display:flex;flex-direction:column;justify-content:center'>
        <div style='font-size:24px;font-weight:700;letter-spacing:.12em;color:{MUTED}'>DE QUE DIA</div>
        <div style='font-size:46px;font-weight:700;letter-spacing:-.035em;line-height:1.08;margin-top:10px;text-wrap:balance'>{quando}</div></div>
    </div>
    <div style='padding:30px 38px;border-top:2px solid {FIO};font-size:33px;line-height:1.36;color:{INK};text-wrap:balance'>{texto}</div>
  </div>
  {extra}{fonte(fonte_txt)}</div>""", idx, T)


def post_21():
    T = 6
    def tile(nome, tipo, quando, ip):
        cor = MENTA if tipo == "venda" else "#fff"
        return f"""<div style='background:{TINTA_2};border:2px solid {TINTA_FIO};border-radius:30px;padding:28px 30px 26px;display:flex;flex-direction:column;justify-content:space-between;height:240px'>
  <div style='display:flex;align-items:center;gap:16px'>
    <div style='width:60px;height:60px;border-radius:18px;background:#13261C;display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(ip, 34, MENTA, 2)}</div>
    <div style='font-size:27px;font-weight:600;color:{DARK_TEXTO};line-height:1.15'>{nome}</div></div>
  <div><div class='big' style='font-size:78px;line-height:.92;color:{cor};letter-spacing:-.05em'>{tipo}</div>
    <div style='font-size:25px;font-weight:500;color:{DARK_TEXTO};margin-top:8px'>{quando}</div></div></div>"""
    s = [capa("tinta", f"""<div class='eyebrow'>Imposto de Renda 2027 · exterior</div>
<div class='h1' style='font-size:108px'>Qual <span style='color:{MENTA}'>dólar</span> vai na declaração?</div>
<div style='display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:52px'>{''.join(tile(*c) for c in CASOS)}</div>""", 1, T)]
    s.append(caso(1, "Saldo de conta lá fora.", "venda", "31 de dezembro", "O saldo do último dia do ano vira reais pelo dólar de venda desse dia.",
                  faixa(I_CHECK, "Conta que não rende juros: a variação do câmbio não paga imposto.", SOFT, BRAND_DARK, tam=30),
                  "Receita Federal, Perguntas e Respostas IRPF 2026, perguntas 469 e 645.", T, 2))
    s.append(caso(2, "Bem comprado lá fora.", "venda", "o dia da compra", "O preço pago vira dólar e depois reais, pela cotação do dia em que você comprou.",
                  faixa(I_TAG, "Depois disso, o valor fica como está: bem não é atualizado pelo câmbio nem pelo mercado.", SOFT, BRAND_DARK, tam=30),
                  "Perguntas e Respostas IRPF 2026, pergunta 479 · Lei 9.249/1995, art. 17.", T, 3))
    s.append(caso(3, "Salário ou aluguel recebido de fora.", "compra", "o último dia útil da 1ª quinzena do mês anterior", "Recebeu em maio? Vale o dólar de compra do meio de abril.",
                  faixa(I_ALERT, "É a única das quatro que usa o dólar de compra.", tam=30),
                  "Receita Federal, Perguntas e Respostas IRPF 2026, pergunta 171, e tabela de conversão.", T, 4, tam=74))
    s.append(caso(4, "Rendimento de aplicação lá fora.", "venda", "o dia em que o dinheiro entrou", "Juros e dividendos viram reais pelo dólar do dia em que você recebeu. Na venda, o custo fica no dólar do dia da compra: o câmbio entra no ganho.",
                  faixa(I_PERCENT, "Esses rendimentos pagam 15% na declaração anual.", SOFT, BRAND_DARK, tam=30),
                  "Lei 14.754/2023, arts. 2º, 3º e 15 · Perguntas e Respostas IRPF 2026, pergunta 474.", T, 5, tam=76))
    s.append(fechamento_verde("Guarde a data. O dólar sai dela.",
                              "No timtimcash Premium, cada remessa fica com a data e o câmbio. Remessas ao exterior.", 6, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 24/03 · Ganha até R$ 5 mil? O que muda no seu IR (verde suave)
# Lei 15.270/2025 e tabelas de 2026 da Receita (FATOS.md de janeiro, 5d, conferidos na fonte; tabela anual conferida em 16/12/2026).
SIMPL_MES, RED_MAX = D("607.20"), D("312.89")
def imposto_mes(bruto):            # tabela mensal de 2026 com o desconto simplificado
    base = D(bruto) - SIMPL_MES
    for teto, aliq, ded in [(D("2428.80"), D("0"), D("0")), (D("2826.65"), D("0.075"), D("182.16")), (D("3751.05"), D("0.15"), D("394.16")),
                            (D("4664.68"), D("0.225"), D("675.49")), (D("1e12"), D("0.275"), D("908.73"))]:
        if base <= teto: return q2(base * aliq - ded)
def reducao_mes(bruto):
    b = D(bruto)
    if b <= 5000: return min(RED_MAX, imposto_mes(b))
    return max(D("0"), q2(D("978.62") - D("0.133145") * b))
assert imposto_mes(5000) == RED_MAX and reducao_mes(5000) == RED_MAX and reducao_mes(7350) == D("0.00")
R6, R7 = reducao_mes(6000), reducao_mes(7000)
assert R6 == D("179.75") and D("46.60") <= R7 <= D("46.61")
RED_ANO_MAX, LIM_ANO_1, LIM_ANO_2 = D("2694.15"), D("60000"), D("88200")
assert q2(D("8429.73") - D("0.095575") * LIM_ANO_2) == D("0.01") or q2(D("8429.73") - D("0.095575") * LIM_ANO_2) == D("0.02") or abs(D("8429.73") - D("0.095575") * LIM_ANO_2) < D("0.03")
OBRIG_2026 = D("35584")


def post_24():
    T = 7
    s = [capa("suave", f"""<div class='eyebrow'>Imposto de Renda 2027</div>
<div class='h1' style='font-size:100px'>Ganha até <span style='color:{BRAND_DEEP};white-space:nowrap'>R$ 5 mil?</span> O que muda no seu IR.</div>
<div style='display:flex;gap:18px;margin-top:56px'>
  <div style='flex:1.1;background:#fff;border-radius:30px;padding:34px 36px' class='sombra'><div style='font-size:26px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>IMPOSTO DO MÊS</div>
    <div class='big' style='font-size:150px;line-height:.95;color:{BRAND_DARK};margin-top:8px'>R$ 0</div><div style='font-size:28px;font-weight:600;color:{INK};margin-top:10px'>até R$ 5.000 por mês</div></div>
  <div style='flex:.9;background:{BRAND_DEEP};color:#fff;border-radius:30px;padding:34px 36px;display:flex;flex-direction:column;justify-content:space-between'>
    <div style='font-size:26px;font-weight:700;letter-spacing:.1em;color:{MENTA}'>DESDE</div><div><div style='font-size:60px;font-weight:700;letter-spacing:-.04em;line-height:1'>janeiro de 2026</div>
    <div style='font-size:27px;font-weight:500;margin-top:12px;line-height:1.25'>e, em 2027, pela primeira vez na declaração</div></div></div>
</div>""", 1, T)]

    def col(rot, v, altura, cor, cor_txt):
        return f"""<div style='flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:360px'>
  <div class='big' style='font-size:56px;color:{cor_txt}'>{v}</div>
  <div style='width:220px;height:{altura}px;border-radius:22px 22px 0 0;background:{cor};margin-top:14px'></div>
  <div style='width:100%;border-top:3px solid {INK};padding-top:14px;text-align:center;font-size:28px;font-weight:600;color:{MUTED}'>{rot}</div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>No contracheque</div>
<div class='h2' style='font-size:78px'>Até R$ 5.000 por mês, o imposto é zero.</div>
<div class='visual' style='margin-top:44px'>{cartao(f"<div style='display:flex;gap:30px;padding:0 30px'>{col('pela tabela', reais(RED_MAX), 230, CORAL, CORAL_FORTE)}{col('com a redução', 'R$ 0', 6, BRAND, BRAND_DARK)}</div>", pad='36px 40px 30px')}
{nota('Exemplo: rendimento tributável de R$ 5.000 no mês, com o desconto simplificado. Vale também para o 13º.')}
{fonte('Lei 15.270/2025 · Receita Federal, tabelas de 2026.', 'Fontes:')}</div>""", 2, T))

    # 3 · a redução parcial, de R$ 5.000 a R$ 7.350
    W, Hh, x0, x1 = 800, 340, 70, 730
    fx = lambda r: x0 + (r - 5000) / 2350 * (x1 - x0)
    fy = lambda v: 80 + (1 - v / 312.89) * (Hh - 110)
    pts = [(5000, float(RED_MAX)), (6000, float(R6)), (7350, 0.0)]
    marc = "".join(f"<circle cx='{fx(r):.1f}' cy='{fy(v):.1f}' r='13' fill='{BRAND}' stroke='#fff' stroke-width='5'/>" for r, v in pts)
    rot = "".join(f"<text x='{fx(r):.1f}' y='{fy(v) - 26:.1f}' text-anchor='middle' font-size='30' font-weight='700' fill='{INK}'>{'R$ ' + num(v, 2) if v else 'R$ 0'}</text>" for i, (r, v) in enumerate(pts))
    eixo = "".join(f"<text x='{fx(r):.1f}' y='{Hh + 44}' text-anchor='middle' font-size='26' font-weight='600' fill='{MUTED}'>{t}</text>" for r, t in [(5000, 'R$ 5.000'), (6000, 'R$ 6.000'), (7350, 'R$ 7.350')])
    graf = f"""<svg width='{W}' height='{Hh + 60}' viewBox='0 0 {W} {Hh + 60}' style='display:block;margin:0 auto;font-family:Inter'>
  <path d='M{fx(5000):.1f} {fy(312.89):.1f} L{fx(7350):.1f} {fy(0):.1f} L{fx(7350):.1f} {Hh - 30} L{fx(5000):.1f} {Hh - 30} Z' fill='{SOFT}'/>
  <line x1='{x0 - 30}' y1='{Hh - 30}' x2='{W - 10}' y2='{Hh - 30}' stroke='{INK}' stroke-width='3'/>
  <path d='M{fx(5000):.1f} {fy(312.89):.1f} L{fx(7350):.1f} {fy(0):.1f}' stroke='{BRAND}' stroke-width='7' stroke-linecap='round' fill='none'/>{marc}{rot}{eixo}</svg>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Acima de R$ 5.000</div>
<div class='h2' style='font-size:78px'>Até R$ 7.350, o desconto diminui aos poucos.</div>
<div class='visual' style='margin-top:40px'>{cartao(f"<div style='font-size:26px;font-weight:700;letter-spacing:.1em;color:{MUTED};margin-bottom:6px'>REDUÇÃO DO IMPOSTO NO MÊS</div>{graf}", pad='32px 28px 22px')}
{nota('Redução = R$ 978,62 − 0,133145 × o rendimento tributável do mês. A partir de R$ 7.350, não há redução.')}
{fonte('Lei 15.270/2025 · Receita Federal, tabelas de 2026.', 'Fontes:')}</div>""", 3, T))

    def faixa_ano(rot, t, sub, fundo, cor, borda):
        return f"""<div style='display:flex;align-items:center;gap:26px;background:{fundo};border:2px solid {borda};border-radius:24px;padding:26px 32px;margin-top:16px'>
  <div style='width:330px;flex:none'><div style='font-size:23px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>RENDIMENTOS DE 2026</div><div class='big' style='font-size:42px;margin-top:6px;color:{INK}'>{rot}</div></div>
  <div><div style='font-size:36px;font-weight:700;letter-spacing:-.03em;color:{cor}'>{t}</div><div style='font-size:26px;color:{MUTED};margin-top:4px;line-height:1.25'>{sub}</div></div></div>"""
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Na declaração de 2027</div>
<div class='h2' style='font-size:78px'>A mesma regra, na conta do ano.</div>
<div class='visual' style='margin-top:30px'>
{faixa_ano('até R$ 60.000', 'Imposto zero', f'redução de até {reais(RED_ANO_MAX)}', SOFT, BRAND_DEEP, SOFT)}
{faixa_ano('até R$ 88.200', 'Redução parcial', 'menor a cada real a mais', '#fff', INK, FIO)}
{faixa_ano('acima disso', 'Sem redução', 'vale a tabela do ano', '#fff', MUTED, FIO)}
{nota('Rendimentos tributáveis do ano. É a primeira declaração com a regra nova.')}
{fonte('Lei 15.270/2025 (Lei 9.250/1995, art. 11-A).')}</div>""", 4, T))

    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Atenção</div>
<div class='h2' style='font-size:78px'>Imposto zero não dispensa a declaração.</div>
<div class='p' style='margin-top:22px;font-size:37px'>Quem está obrigado continua obrigado, por renda, bens ou investimentos.</div>
<div class='visual' style='margin-top:40px'><div style='display:grid;grid-template-columns:1fr 1fr;gap:20px'>
  <div style='background:#fff;border:2px solid {FIO};border-radius:24px;padding:30px 32px'><div style='font-size:23px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>EM 2026, DECLAROU QUEM TEVE</div>
    <div class='big' style='font-size:66px;line-height:1;margin-top:12px'>{reais(OBRIG_2026, False)}</div><div style='font-size:27px;line-height:1.3;color:{MUTED};margin-top:12px'>ou mais de rendimentos tributáveis no ano anterior</div></div>
  <div style='background:{AMBAR_SUAVE};border-radius:24px;padding:30px 32px'><div style='font-size:23px;font-weight:700;letter-spacing:.1em;color:{AMBER_TEXT}'>PARA 2027</div>
    <div style='font-size:40px;font-weight:700;letter-spacing:-.03em;line-height:1.1;margin-top:12px'>As regras ainda não saíram.</div><div style='font-size:27px;line-height:1.3;color:{INK};margin-top:12px'>Em 2026, a Receita anunciou em 16 de março.</div></div>
</div>{fonte('Receita Federal, regras da declaração de 2026.')}</div>""", 5, T))

    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Na outra ponta</div>
<div class='h2' style='font-size:78px'>O que mudou para a renda alta.</div>
<div class='visual' style='margin-top:44px'>{cartao(
    item(I_PERCENT, "10% retidos na fonte", "sobre lucros e dividendos acima de R$ 50 mil no mês, pagos pela mesma empresa à mesma pessoa.", tam_t=41, tam_s=31, pad=34)
    + item(I_ALTA, "Tributação mínima", "para quem soma mais de R$ 600 mil de rendimentos no ano. Começa na declaração de 2027.", ultimo=True, tam_t=41, tam_s=31, pad=34), pad="14px 40px")}
{fonte('Lei 15.270/2025 (Lei 9.250/1995, arts. 6º-A e 16-A).')}</div>""", 6, T))
    s.append(fechamento_verde("Confira o seu contracheque de 2026.",
                              "E acompanhe a renda do ano em Visão geral, no timtimcash. No plano Grátis, no computador ou no celular.", 7, T))
    return [sem_quebra(h) for h in s]


POSTS = {P21: post_21, P24: post_24}
if __name__ == "__main__":
    gerar(POSTS, sys.argv[1:])
