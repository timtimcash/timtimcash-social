# -*- coding: utf-8 -*-
"""Os 2 carrosséis do primeiro lote (para salvar), no kit dos carrosséis aprovados (carrossel.py), 1080 × 1350:
- 12/12 · "Quanto dá para gastar por semana?" (capa verde, no lugar de "8 siglas do seu dinheiro");
- 18/12 · "Meio a meio ou pela renda?" (capa papel, no lugar de "Quanto você tem de verdade?").
Sem tela do site: são contas de exemplo, marcadas como exemplo, que fecham. Grava em lote1/saida_c/<pasta>/NN.jpg.
"""
import os, sys
sys.path.insert(0, "/home/claude/timtimcash-social/gerador/semanas/2026-11/kit")
from carrossel import *          # noqa: F401,F403

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA_C = os.path.join(AQUI, "saida_c")
NB = " "
MENOS = "−"
PC2 = "2026-12-12_quanto-da-para-gastar-por-semana"
PC1 = "2026-12-18_meio-a-meio-ou-pela-renda"

I_LUZ = '<path d="M13 3 5 13.5h6L10 21l8-10.5h-6z"/>'
I_WIFI = '<path d="M3.5 9.5a12 12 0 0 1 17 0"/><path d="M6.5 12.8a7.6 7.6 0 0 1 11 0"/><path d="M9.6 16a3.2 3.2 0 0 1 4.8 0"/><path d="M12 19.2h.01"/>'
I_ONIBUS = '<rect x="4.5" y="3.5" width="15" height="14" rx="2.5"/><path d="M4.5 10.5h15M8 17.5v2.5M16 17.5v2.5"/><path d="M8 14h.01M16 14h.01"/>'
I_COFRE = '<rect x="3.5" y="5" width="17" height="14" rx="2.5"/><circle cx="12" cy="12" r="3.2"/><path d="M6.5 19v1.5M17.5 19v1.5"/>'
I_PESSOAS = '<circle cx="8.5" cy="8" r="3"/><circle cx="16.5" cy="9" r="2.5"/><path d="M3 19.5c.6-3.2 2.9-5 5.5-5s4.9 1.8 5.5 5"/><path d="M14.5 14.8c2.6-.5 5.2.9 6 4.2"/>'

FIXAS = [(I_CASA, "Aluguel", 1100), (I_LUZ, "Luz e água", 180), (I_WIFI, "Internet e celular", 120),
         (I_ONIBUS, "Transporte", 250), (I_CARTAO, "Parcelas que já existem", 150)]
SAL = 3000
TOT_FIXAS = sum(v for *_, v in FIXAS)
RES = SAL * 10 // 100
SOBRA = SAL - TOT_FIXAS - RES
SEM = SOBRA // 4
assert (TOT_FIXAS, RES, SOBRA, SEM) == (1800, 300, 900, 225)


def r(v):
    return brl(v, cent=False).replace("R$ ", "R$" + NB)


def linha(ip, titulo, valor, ultimo=False):
    return f"""<div style='display:flex;gap:26px;align-items:center;padding:16px 0;{'' if ultimo else f'border-bottom:2px solid {FIO};'}'>
  {azulejo(ip, 76, 38)}<div style='flex:1;font-size:36px;font-weight:600;letter-spacing:-.02em'>{titulo}</div>
  <div class='num' style='font-size:38px;font-weight:700;letter-spacing:-.03em'>{r(valor)}</div></div>"""


def semanas(fundo_bloco="#fff", borda=FIO, cor_s=MUTED, cor_v=BRAND_DEEP, alt=200):
    return "<div style='display:flex;gap:18px'>" + "".join(
        f"<div style='flex:1;height:{alt}px;border-radius:28px;background:{fundo_bloco};border:2px solid {borda};display:flex;flex-direction:column;"
        f"align-items:center;justify-content:center;gap:12px'><span style='font-size:24px;font-weight:700;letter-spacing:.12em;color:{cor_s}'>SEMANA {i + 1}</span>"
        f"<span class='num' style='font-size:44px;font-weight:700;letter-spacing:-.04em;color:{cor_v}'>{r(SEM)}</span></div>" for i in range(4)) + "</div>"


def post_semana():
    T = 6
    s = [capa("verde", f"""<div class='eyebrow'>A conta da semana</div>
<div class='h1' style='font-size:104px'>Quanto dá para gastar por semana?</div>
<div class='visual' style='margin-top:56px'>{semanas('rgba(255,255,255,.14)', 'rgba(255,255,255,.28)', '#fff', '#fff', 210)}</div>""", 1, T)]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Passo 1 · no dia do salário</div>
<div class='h2'>Separe o que já tem dono.</div>
<div class='visual' style='margin-top:30px'><div class='card' style='padding:4px 40px'>
  {''.join(linha(ip, t, v, i == len(FIXAS) - 1) for i, (ip, t, v) in enumerate(FIXAS))}
</div>
<div style='display:flex;justify-content:space-between;align-items:baseline;margin-top:26px;padding:0 8px'>
  <span style='font-size:34px;font-weight:600;color:{MUTED}'>Contas fixas do exemplo</span>
  <span class='num' style='font-size:52px;font-weight:700;letter-spacing:-.04em;color:{CORAL_FORTE}'>{r(TOT_FIXAS)}</span></div>
{nota_ex()}</div>""", 2, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Passo 2</div>
<div class='h2'>Guarde antes de gastar.</div>
<div class='p' style='margin-top:26px'>A reserva sai no dia do salário, antes das compras. No exemplo, 10%.</div>
<div class='visual' style='margin-top:48px;display:flex;align-items:center;gap:24px'>
  <div class='card' style='flex:1;padding:34px 36px'><div class='rot'>Salário</div><div class='big num' style='font-size:64px;margin-top:8px'>{r(SAL)}</div></div>
  {svg_icone(I_SETA_DIR if 'I_SETA_DIR' in globals() else '<path d="M5 12h14M13 6l6 6-6 6"/>', 64, BRAND_DARK, 2.4)}
  <div class='card' style='flex:1;padding:34px 36px;background:{SOFT};border-color:{SOFT}'><div class='rot' style='color:{BRAND_DEEP}'>Reserva</div>
    <div class='big num' style='font-size:64px;margin-top:8px;color:{BRAND_DEEP}'>{r(RES)}</div></div>
</div>
<div class='p' style='margin-top:40px;font-size:36px'>Começou com menos? Vale qualquer valor. O hábito vem antes do número.</div>""", 3, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Passo 3</div>
<div class='h2'>Divida o resto pelas semanas.</div>
<div class='visual' style='margin-top:40px'>
  <div class='card' style='padding:30px 40px;font-size:40px;font-weight:600;letter-spacing:-.02em;line-height:1.6'>
    <div class='num' style='display:flex;justify-content:space-between'><span>Salário</span><span>{r(SAL)}</span></div>
    <div class='num' style='display:flex;justify-content:space-between;color:{CORAL_FORTE}'><span>Contas fixas</span><span>{MENOS}{r(TOT_FIXAS)}</span></div>
    <div class='num' style='display:flex;justify-content:space-between;color:{BRAND_DARK}'><span>Reserva</span><span>{MENOS}{r(RES)}</span></div>
    <div class='fio' style='margin:10px 0'></div>
    <div class='num' style='display:flex;justify-content:space-between;font-weight:700'><span>Sobra, para 4 semanas</span><span>{r(SOBRA)}</span></div>
  </div>
  <div style='margin-top:30px'>{semanas(SOFT, SOFT)}</div>
</div>{nota_ex()}""", 4, T))
    branco = lambda w: f"<span style='display:inline-block;width:{w}px;border-bottom:3px dotted #B9B5A8;height:40px;vertical-align:-10px'></span>"
    campos = [("Salário", "R$" + NB + branco(220)), (MENOS + " Contas fixas", "R$" + NB + branco(220)), (MENOS + " Reserva", "R$" + NB + branco(220)),
              ("= Sobra", "R$" + NB + branco(220)), ("÷ Semanas até o próximo salário", branco(120)), ("= Por semana", "R$" + NB + branco(220))]
    linhas = "".join(f"""<div style='display:flex;justify-content:space-between;align-items:flex-end;padding:22px 0;{'' if i == len(campos) - 1 else f'border-bottom:2px solid {FIO};'}'>
  <span style='font-size:36px;font-weight:{700 if t.startswith("=") else 600};letter-spacing:-.02em'>{t}</span><span style='font-size:36px;font-weight:600'>{c}</span></div>"""
                     for i, (t, c) in enumerate(campos))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Salve este post</div>
<div class='h2'>A sua conta da semana.</div>
<div class='visual' style='margin-top:40px'><div class='card' style='padding:6px 44px'>{linhas}</div></div>""", 5, T))
    s.append(fechamento_verde("Gaste pela semana, não pelo saldo.",
                              "Em Pendentes, o que já tem dono no mês. No plano Grátis do timtimcash, no computador ou no celular.", 6, T))
    return [sem_quebra(h) for h in s]


def nota_ex(txt="Exemplo ilustrativo."):
    return f"<div class='nota'>{txt}</div>"


R1, R2, CASA = 6000, 3000, 3000


def pessoa(quem, valor, pct, sobra, cor_barra, cor_txt):
    return f"""<div style='margin-top:30px'>
  <div style='display:flex;justify-content:space-between;align-items:baseline'><span style='font-size:40px;font-weight:700;letter-spacing:-.03em'>{quem}: {r(valor)}</span>
    <span class='num' style='font-size:56px;font-weight:700;letter-spacing:-.04em;color:{cor_txt}'>{pct}%</span></div>
  <div style='margin-top:14px;height:46px;border-radius:999px;background:{FIO};overflow:hidden'><div style='width:{pct}%;height:46px;border-radius:999px;background:{cor_barra}'></div></div>
  <div style='margin-top:10px;font-size:30px;font-weight:600;color:{MUTED}'>do salário · sobram {r(sobra)}</div></div>"""


def faixa_capa(rot, a, b, cor_a, cor_b, ta, tb):
    return f"""<div style="margin-top:30px"><div style="font-size:32px;font-weight:700;color:{BRAND_DEEP}">{rot}</div>
  <div style="margin-top:12px;display:flex;height:110px;border-radius:28px;overflow:hidden">
    <div style="width:{a}%;background:{cor_a};display:flex;align-items:center;padding-left:28px;font-size:38px;font-weight:700;color:#fff">{ta}</div>
    <div style="width:{b}%;background:{cor_b};display:flex;align-items:center;padding-left:28px;font-size:38px;font-weight:700;color:#fff">{tb}</div></div></div>"""


def post_casal():
    T = 7
    assert (CASA / 2 / R1, CASA / 2 / R2) == (.25, .5)
    s = [capa("papel", f"""<div class='eyebrow'>Dinheiro a dois</div>
<div class='h1' style='font-size:104px'>Meio a meio ou pela renda?</div>
<div class='visual' style='margin-top:30px'>
  {faixa_capa("Meio a meio", 50, 50, CORAL, CORAL_FORTE, r(1500), r(1500))}
  {faixa_capa("Pela renda", 66.7, 33.3, BRAND, BRAND_DEEP, r(2000), r(1000))}
</div>""", 1, T)]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>O exemplo</div>
<div class='h2'>Rendas diferentes, uma casa.</div>
<div class='visual' style='margin-top:44px;display:flex;flex-direction:column;gap:20px'>
  <div class='card' style='display:flex;justify-content:space-between;align-items:center;padding:34px 44px'><span class='rot' style='font-size:38px'>Você ganha</span><span class='big num' style='font-size:64px'>{r(R1)}</span></div>
  <div class='card' style='display:flex;justify-content:space-between;align-items:center;padding:34px 44px'><span class='rot' style='font-size:38px'>Seu par ganha</span><span class='big num' style='font-size:64px'>{r(R2)}</span></div>
  <div class='card' style='display:flex;justify-content:space-between;align-items:center;padding:34px 44px;background:{INK};border-color:{INK}'><span class='rot' style='font-size:38px;color:{DARK_TEXTO}'>A casa custa, por mês</span><span class='big num' style='font-size:64px;color:#fff'>{r(CASA)}</span></div>
</div>
<div class='nota'>Aluguel, contas e mercado. Exemplo ilustrativo.</div>""", 2, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Jeito 1</div>
<div class='h2'>Meio a meio: {r(1500)} cada.</div>
<div class='visual' style='margin-top:20px'>
  {pessoa("Você", 1500, 25, 4500, CORAL, CORAL_FORTE)}
  {pessoa("Seu par", 1500, 50, 1500, CORAL, CORAL_FORTE)}
</div>
<div class='p' style='margin-top:40px'>Simples de combinar. Pesa mais para quem ganha menos.</div>""", 3, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Jeito 2</div>
<div class='h2'>Pela renda: {r(2000)} e {r(1000)}.</div>
<div class='visual' style='margin-top:20px'>
  {pessoa("Você", 2000, 33, 4000, BRAND, BRAND_DARK)}
  {pessoa("Seu par", 1000, 33, 2000, BRAND, BRAND_DARK)}
</div>
<div class='p' style='margin-top:40px'>Cada um põe a mesma parte do que ganha: um terço, no exemplo.</div>""", 4, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Jeito 3</div>
<div class='h2'>Tudo junto.</div>
<div class='p' style='margin-top:26px'>As duas rendas entram num lugar só, a casa sai dali, e o resto vocês combinam.</div>
<div class='visual' style='margin-top:44px'><div class='card' style='padding:34px 44px;font-size:40px;font-weight:600;line-height:1.7'>
  <div class='num' style='display:flex;justify-content:space-between'><span>Rendas</span><span>{r(R1 + R2)}</span></div>
  <div class='num' style='display:flex;justify-content:space-between;color:{CORAL_FORTE}'><span>Casa</span><span>{MENOS}{r(CASA)}</span></div>
  <div class='fio' style='margin:10px 0'></div>
  <div class='num' style='display:flex;justify-content:space-between;font-weight:700'><span>Para combinar</span><span>{r(R1 + R2 - CASA)}</span></div>
</div></div>
<div class='p' style='margin-top:36px;font-size:36px'>Pede confiança e regras claras para os gastos de cada um.</div>""", 5, T))
    perg = [("O que entra na conta da casa?", "Aluguel, contas, mercado, e o resto?"),
            ("Cada um põe quanto?", "Um valor fixo ou uma parte da renda."),
            ("E quando a renda de alguém muda?", "Combinem antes de precisar.")]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Salve e mostre para o seu par</div>
<div class='h2'>Combinem em 3 perguntas.</div>
<div class='visual' style='margin-top:40px'><div class='card' style='padding:6px 44px'>
  {''.join(f"<div style='display:flex;gap:26px;align-items:center;padding:28px 0;{'' if i == 2 else f'border-bottom:2px solid {FIO};'}'><div style='width:58px;height:58px;border-radius:50%;background:{BRAND};color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:700;flex:none'>{i + 1}</div><div><div style='font-size:40px;font-weight:700;letter-spacing:-.03em'>{q}</div><div style='font-size:30px;color:{MUTED};margin-top:8px'>{a}</div></div></div>" for i, (q, a) in enumerate(perg))}
</div></div>""", 6, T))
    s.append(fechamento_verde("Quanto custa a casa de vocês?",
                              "Na Visão geral do timtimcash, os gastos do mês por categoria. No plano Grátis, no computador ou no celular.", 7, T))
    return [sem_quebra(h) for h in s]


POSTS = {PC2: post_semana, PC1: post_casal}

if __name__ == "__main__":
    renderizar(POSTS, saida=SAIDA_C)
