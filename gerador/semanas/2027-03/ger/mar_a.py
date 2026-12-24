# -*- coding: utf-8 -*-
"""Carrosséis de março de 2027, parte A: 01/03 (IR: 7 papéis), 13/03 (5 direitos na compra pela internet) e 17/03 (malha fina).
python3 mar_a.py [pasta ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *

P01 = "2027-03-01_ir-7-papeis-para-juntar-agora"
P13 = "2027-03-13_comprou-pela-internet-5-direitos"
P17 = "2027-03-17_malha-fina-4-numeros"


# ================================================================ 01/03 · IR 2027: 7 papéis para juntar agora (papel)
PAPEIS = [("Informe do trabalho", I_DOC), ("Informes dos bancos", I_BANCO), ("Saúde", I_SAUDE), ("Educação", I_LIVRO),
          ("Dependentes", I_PESSOAS), ("Bens", I_CHAVE), ("Lá fora", I_GLOBO)]
LIMITE_INSTRUCAO = D("3561.50")       # Receita, tabelas de 2026 (ano-calendário 2026): limite anual de despesas com instrução


def post_01():
    T = 7
    def folha(n, nome, ip):
        return f"""<div style='background:#fff;border:2px solid {FIO};border-radius:24px;padding:22px 22px 20px;height:186px;display:flex;flex-direction:column;justify-content:space-between' class='sombra'>
  <div style='display:flex;justify-content:space-between;align-items:flex-start'><span class='big' style='font-size:62px;line-height:.9;color:{BRAND_DARK}'>{n}</span>{svg_icone(ip, 40, CINZA_ESCURO, 2)}</div>
  <div style='font-size:25px;font-weight:600;line-height:1.15;letter-spacing:-.015em'>{nome}</div></div>"""
    grade = "".join(folha(i + 1, n, ip) for i, (n, ip) in enumerate(PAPEIS))
    capa_ = capa("papel", f"""<div class='eyebrow'>Imposto de Renda 2027</div>
<div class='h1' style='font-size:112px'>7 papéis para <span style='color:{BRAND_DARK};white-space:nowrap'>juntar agora.</span></div>
<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:60px'>{grade}</div>""", 1, T)
    s = [capa_]
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Papéis 1 e 2 · renda</div>
<div class='h2'>O que você recebeu em 2026.</div>
<div class='visual' style='margin-top:44px'>{cartao(
    item(I_DOC, "Informe de rendimentos do trabalho", "Da empresa ou do INSS. O prazo para entregar terminou no último dia útil de fevereiro.", n=1, tam_t=41, tam_s=31, pad=34)
    + item(I_BANCO, "Informes dos bancos e corretoras", "O saldo de cada conta em 31/12 e os rendimentos do ano. Saem no site ou no aplicativo de cada banco.", ultimo=True, n=2, tam_t=41, tam_s=31, pad=34), pad="14px 40px")}
{faixa(I_ALERT, "Não chegou? Peça ao RH. O valor do informe é o que a Receita também recebe.", tam=31)}</div>""", 2, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Papéis 3 e 4 · o que reduz o imposto</div>
<div class='h2'>Saúde e educação, com comprovante.</div>
<div class='visual' style='margin-top:44px'>{cartao(
    item(I_SAUDE, "Recibos e notas de saúde", "Médico, dentista, exames, hospital e plano. Sem limite de valor. Com nome e CPF ou CNPJ de quem recebeu.", n=3, tam_t=41, tam_s=31, pad=34)
    + item(I_LIVRO, "Comprovantes de educação", f"Escola, faculdade e curso técnico. Até {reais(LIMITE_INSTRUCAO)} por pessoa no ano.", ultimo=True, n=4, tam_t=41, tam_s=31, pad=34), pad="14px 40px")}
{fonte("Lei 9.250/1995, art. 8º · Receita Federal, tabelas do ano-calendário 2026.", "Fontes:")}</div>""", 3, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Papéis 5 e 6 · família e patrimônio</div>
<div class='h2'>Dependentes e bens.</div>
<div class='visual' style='margin-top:44px'>{cartao(
    item(I_PESSOAS, "Dados dos dependentes", "O CPF de cada um. Se o dependente teve renda em 2026, ela entra na sua declaração.", n=5, tam_t=41, tam_s=31, pad=34)
    + item(I_CHAVE, "Compra e venda de bens", "Imóvel, carro, financiamento: contrato, data e o que foi pago no ano.", ultimo=True, n=6, tam_t=41, tam_s=31, pad=34), pad="14px 40px")}
{faixa(I_TAG, "Bem entra pelo valor que você pagou, sem atualizar pelo preço de mercado.", SOFT, BRAND_DARK, tam=31)}</div>""", 4, T))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Papel 7 · lá fora</div>
<div class='h2'>O que está no exterior.</div>
<div class='visual' style='margin-top:44px'>{cartao(
    item(I_GLOBO, "Extratos de fora do país", "O saldo de cada conta em 31/12/2026 e os rendimentos recebidos no ano, conta por conta.", ultimo=True, n=7, tam_t=41, tam_s=31, pad=34), pad="14px 40px")}
<div style='display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:22px'>
  <div style='background:{SOFT};border-radius:24px;padding:30px 32px'><div class='big' style='font-size:76px;color:{BRAND_DEEP};line-height:1'>15%</div>
    <div style='font-size:27px;line-height:1.3;color:{BRAND_DEEP};margin-top:12px;font-weight:500'>sobre os rendimentos de aplicações no exterior, na declaração anual</div></div>
  <div style='background:#fff;border:2px solid {FIO};border-radius:24px;padding:30px 32px'><div class='big' style='font-size:76px;line-height:1'>31/12</div>
    <div style='font-size:27px;line-height:1.3;color:{MUTED};margin-top:12px;font-weight:500'>a data do saldo que vai em Bens e Direitos</div></div>
</div>{fonte("Lei 14.754/2023, art. 2º.")}</div>""", 5, T))
    c = cx(P01)["celular-exportar-2026.png"]
    assert "Ano 2026" in c["periodo"][4] and "336 lançamentos" in c["total"][4]
    esq = rec(P01, "celular-exportar-2026.png", c["titulo"][1] - 24, c["periodo"][1] + c["periodo"][3] + 24, largura=700)
    dir_ = rec(P01, "celular-exportar-2026.png", c["formato"][1] - 18, c["botao"][1] + c["botao"][3] + 16, largura=700)
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>No timtimcash</div>
<div class='h3'>O ano de 2026 num arquivo.</div>
<div class='p' style='margin-top:16px;font-size:35px'>Em Exportar, escolha o ano e o formato Excel. Sai tudo o que você lançou, para conferir com os informes.</div>
<div class='visual' style='margin-top:40px'><div style='display:flex;flex-direction:column;gap:20px;align-items:center'>{esq}{dir_}</div>{NOTA_TELA}</div>""", 6, T))
    s.append(fechamento_verde("Junte agora. Declare sem correria.",
                              "Exportar no timtimcash. No plano Grátis, no computador ou no celular.", 7, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 13/03 · Comprou pela internet? 5 direitos que valem para você (verde suave)
def direito(n, titulo, texto, visual, fonte_txt, T, idx, tam=84):
    return slide("light", EXTRA + f"""
<div class='eyebrow'>Direito {n} de 5</div>
<div class='h2' style='font-size:{tam}px'>{titulo}</div>
<div class='p' style='margin-top:24px;font-size:38px'>{texto}</div>
<div class='visual' style='margin-top:48px'>{visual}{fonte(fonte_txt)}</div>""", idx, T)


def post_13():
    T = 7
    # a caixa da compra, com o selo da devolução
    codigo = "".join(f"<rect x='{470 + x}' y='330' width='{w}' height='74' fill='{INK}'/>" for x, w in ((0, 6), (12, 3), (20, 9), (34, 4), (44, 3), (52, 10), (68, 4), (78, 7), (91, 3), (100, 9), (114, 4), (124, 6)))
    caixa_ = f"""<div style='position:relative;width:896px;height:560px'><svg width='896' height='560' viewBox='0 0 896 560' fill='none' style='display:block;overflow:visible'>
  <ellipse cx='448' cy='540' rx='350' ry='20' fill='{BRAND_DEEP}' opacity='.16'/>
  <path d='M128 150 208 40h480l80 110z' fill='#EFECE2'/><path d='M400 150l22-110h52l22 110z' fill='{BRAND}'/>
  <path d='M128 150h640v352a34 34 0 0 1-34 34H162a34 34 0 0 1-34-34z' fill='#fff'/><path d='M400 150h96v112l-24-18-24 18-24-18-24 18z' fill='{BRAND}'/>
  <path d='M128 150h640' stroke='#DDD9CC' stroke-width='4'/>
  <rect x='440' y='300' width='260' height='190' rx='16' fill='{BG}' stroke='{FIO}' stroke-width='3'/>{codigo}
  <rect x='470' y='424' width='180' height='12' rx='6' fill='{CINZA_MEDIO}'/><rect x='470' y='450' width='120' height='12' rx='6' fill='{CINZA_CLARO}'/>
  <g stroke='{CINZA_ESCURO}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'><path d='M182 480v-62M164 436l18-18 18 18M242 480v-62M224 436l18-18 18 18'/></g></svg>
  <div style='position:absolute;left:640px;top:-22px;width:216px;height:216px;border-radius:50%;background:{INK};box-shadow:0 0 0 14px {SOFT};display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff'>
    <span class='big' style='font-size:104px;line-height:.92;color:{MENTA}'>7</span><span style='font-size:29px;font-weight:700;letter-spacing:-.02em;line-height:1.1;text-align:center'>dias para<br>desistir</span></div></div>"""
    s = [capa("suave", f"""<div class='eyebrow'>Dia do Consumidor · 15 de março</div>
<div class='h1' style='font-size:104px'>Comprou online?<br><span style='color:{BRAND_DEEP};white-space:nowrap'>5 direitos seus.</span></div>
{caixa_}""", 1, T)]

    # 1 · 7 dias para desistir
    dias = "".join(f"<div style='flex:1;height:132px;border-radius:22px;background:{BRAND if i < 7 else CINZA_CLARO};display:flex;align-items:center;justify-content:center;"
                   f"font-size:52px;font-weight:700;color:{'#fff' if i < 7 else CINZA_ESCURO}'>{i + 1}</div>" for i in range(9))
    v1 = cartao(f"""<div style='display:flex;justify-content:space-between;font-size:26px;font-weight:700;letter-spacing:.1em;color:{MUTED};margin-bottom:16px'><span>DIA EM QUE RECEBEU</span><span style='color:{BRAND_DARK}'>ATÉ O 7º DIA</span></div>
<div style='display:flex;gap:10px'>{dias}</div>
<div style='font-size:33px;color:{INK};font-weight:600;margin-top:26px;line-height:1.3;letter-spacing:-.02em'>Não precisa dizer o motivo. O valor pago volta, corrigido.</div>""", pad="36px 40px 38px")
    s.append(direito(1, "7 dias para desistir.", "Vale para compra feita fora da loja física: site, aplicativo ou telefone. O prazo conta do dia em que o produto chega.", v1,
                     "Código de Defesa do Consumidor, art. 49 · Decreto 7.962/2013, art. 5º.", T, 2))

    # 2 · o anúncio vale
    def op(n, t):
        return f"""<div style='flex:1;background:#fff;border:2px solid {FIO};border-radius:26px;padding:32px 26px 34px;min-height:290px' class='sombra'>
  <div class='big' style='font-size:76px;line-height:1;color:{BRAND_DARK}'>{n}</div><div style='font-size:33px;font-weight:600;line-height:1.22;margin-top:22px;letter-spacing:-.02em'>{t}</div></div>"""
    v2 = f"""<div style='font-size:26px;font-weight:700;letter-spacing:.1em;color:{MUTED};margin-bottom:16px'>SE A LOJA NÃO CUMPRIR, VOCÊ ESCOLHE</div>
<div style='display:flex;gap:16px'>{op(1, 'exigir o que foi anunciado')}{op(2, 'aceitar outro produto equivalente')}{op(3, 'desfazer a compra e receber de volta')}</div>"""
    s.append(direito(2, "O anúncio vale.", "Preço, prazo e condições anunciados obrigam quem vende. Guarde a imagem da oferta.", v2,
                     "Código de Defesa do Consumidor, arts. 30 e 35.", T, 3))

    # 3 · tudo à vista antes de pagar
    def ck(t, sub, ultimo=False):
        return f"""<div style='display:flex;gap:22px;align-items:center;padding:28px 0;{'' if ultimo else f'border-bottom:2px solid {FIO};'}'>
  <div style='width:64px;height:64px;border-radius:50%;background:{SOFT};display:flex;align-items:center;justify-content:center;flex:none'>{svg_icone(I_CHECK, 32, BRAND_DARK, 2.6)}</div>
  <div><div style='font-size:38px;font-weight:700;letter-spacing:-.03em'>{t}</div><div style='font-size:29px;color:{MUTED};margin-top:4px'>{sub}</div></div></div>"""
    v3 = cartao(ck("Quem vende", "nome, CNPJ ou CPF e endereço") + ck("Preço total", "com frete e outras despesas") + ck("Prazo de entrega", "e as condições da oferta")
                + ck("Como desistir", "de forma clara e visível", True), pad="10px 40px")
    s.append(direito(3, "Tudo à vista antes de pagar.", "O site tem de mostrar, em destaque:", v3, "Decreto 7.962/2013, arts. 2º e 5º.", T, 4))

    # 4 · defeito: 90 dias
    def barra_(rot, dias_, larg, cor, txt_cor="#fff"):
        return f"""<div style='display:flex;align-items:center;gap:22px;margin-top:16px'><div style='width:250px;flex:none;font-size:28px;font-weight:600;line-height:1.15'>{rot}</div>
  <div style='height:72px;width:{larg}px;border-radius:18px;background:{cor};display:flex;align-items:center;padding:0 24px;font-size:34px;font-weight:700;color:{txt_cor};white-space:nowrap'>{dias_}</div></div>"""
    v4 = cartao(f"""<div style='font-size:26px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>PRAZO PARA RECLAMAR</div>
{barra_('Produto durável<br><span style="color:' + MUTED + ';font-weight:500;font-size:24px">celular, geladeira</span>', '90 dias', 500, BRAND)}
{barra_('Não durável<br><span style="color:' + MUTED + ';font-weight:500;font-size:24px">comida, cosmético</span>', '30 dias', 190, BRAND_DARK)}
<div style='height:2px;background:{FIO};margin:26px 0 22px'></div>
<div style='font-size:26px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>PRAZO PARA CONSERTAR</div>
{barra_('Loja ou fabricante', '30 dias', 190, CORAL_PALIDO, CORAL_FORTE)}
<div style='font-size:27px;color:{MUTED};margin-top:20px;line-height:1.32'>Não consertou em 30 dias? Você escolhe: troca, dinheiro de volta ou desconto no preço.</div>""", pad="30px 40px")
    s.append(direito(4, "Veio com defeito?<br>Reclame.", "O prazo conta da entrega. Em defeito escondido, do dia em que ele aparece.", v4,
                     "Código de Defesa do Consumidor, arts. 18 e 26.", T, 5, tam=78))

    # 5 · desconto no Pix pode; escondido, não
    def preco(rot, v, cor, fundo, borda):
        return f"""<div style='flex:1;background:{fundo};border:2px solid {borda};border-radius:26px;padding:36px 34px 40px'>
  <div style='font-size:32px;font-weight:600;color:{MUTED}'>{rot}</div><div class='big' style='font-size:96px;color:{cor};margin-top:10px;line-height:1'>{v}</div></div>"""
    v5 = f"""<div style='display:flex;gap:18px'>{preco('No Pix', 'R$ 285', BRAND_DEEP, SOFT, SOFT)}{preco('No cartão', 'R$ 300', INK, '#fff', FIO)}</div>
{faixa(I_EYE, 'A diferença tem de estar informada em local visível, antes da compra.', '#fff', BRAND_DARK, tam=32)}
<div class='nota'>Preços de exemplo.</div>"""
    s.append(direito(5, "Desconto no Pix pode.<br>Escondido, não.", "O preço pode mudar conforme o prazo ou a forma de pagar.", v5,
                     "Lei 13.455/2017 · Lei 10.962/2004, art. 5º-A.", T, 6, tam=76))
    s.append(fechamento_verde("Salve para a próxima compra.",
                              "Anote a compra e a data em Transações, no timtimcash. No plano Grátis, no computador ou no celular.", 7, T))
    return [sem_quebra(h) for h in s]


# ================================================================ 17/03 · Malha fina: 4 números que precisam bater (verde suave)
# Receita Federal, balanço de 2026: 44,39 milhões de declarações recebidas no prazo e cerca de 2,2 milhões retidas em malha (5%).
ENTREGUES_2026, RETIDAS_2026 = D("44.39"), D("2.2")
assert round(RETIDAS_2026 / ENTREGUES_2026 * 100) == 5
QUATRO = [("Rendimentos", "o que você ganhou"), ("Imposto retido", "o que já foi pago"), ("Despesas médicas", "o que você deduz"), ("Dependentes", "quem está com você")]


def numero(n, titulo, sub, esq, dir_, obs, T, idx, rot_esq="VOCÊ DECLARA", rot_dir="A RECEITA RECEBE DE"):
    def lado(rot, txt, fundo, borda):
        return f"""<div style='flex:1;background:{fundo};border:2px solid {borda};border-radius:26px;padding:32px 30px;min-height:300px'>
  <div style='font-size:24px;font-weight:700;letter-spacing:.1em;color:{MUTED}'>{rot}</div><div style='font-size:37px;font-weight:600;line-height:1.24;margin-top:16px;letter-spacing:-.025em;text-wrap:balance'>{txt}</div></div>"""
    return slide("light", EXTRA + f"""
<div class='eyebrow'>Número {n} de 4</div>
<div class='h2'>{titulo}</div>
<div class='p' style='margin-top:24px;font-size:38px'>{sub}</div>
<div class='visual' style='margin-top:48px'>
  <div style='display:flex;align-items:center;gap:14px'>{lado(rot_esq, esq, '#fff', FIO)}
    <div style='width:66px;height:66px;border-radius:50%;background:{BRAND};color:#fff;font-size:44px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none'>=</div>
    {lado(rot_dir, dir_, SOFT, SOFT)}</div>
  {faixa(I_ALERT, obs, tam=32, mt=28)}</div>""", idx, T)


def post_17():
    T = 7
    # as duas folhas, lado a lado: três números batem e um não (valores de exemplo)
    PARES = [("Rendimentos", "62.400,00", "62.400,00"), ("Imposto retido", "3.180,40", "3.180,40"), ("Despesas médicas", "4.250,00", "3.250,00"), ("Dependentes", "1", "1")]
    assert [p[0] for p in PARES] == [q[0] for q in QUATRO]
    def folha_(rot, k):
        ls = "".join(f"""<div style='height:104px;display:flex;flex-direction:column;justify-content:center;border-top:2px solid {FIO}'><span style='font-size:23px;font-weight:600;color:{MUTED}'>{p[0]}</span>
  <b class='big' style='font-size:42px;line-height:1.1;color:{INK if p[1] == p[2] else CORAL_FORTE}'>{p[k]}</b></div>""" for p in PARES)
        return f"<div class='sombra' style='width:414px;background:#fff;border-radius:28px;padding:26px 34px 12px'><div style='font-size:23px;font-weight:700;letter-spacing:.1em;color:{BRAND_DARK};padding-bottom:18px;white-space:nowrap'>{rot}</div>{ls}</div>"
    sinais = "".join(f"<div style='position:absolute;left:409px;top:{85 + 104 * i}px;width:78px;height:78px;border-radius:50%;background:{BRAND if p[1] == p[2] else CORAL};box-shadow:0 0 0 9px {SOFT};color:#fff;display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:700;line-height:1'>{'=' if p[1] == p[2] else '≠'}</div>" for i, p in enumerate(PARES))
    linhas = f"<div style='position:relative;display:flex;justify-content:space-between'>{folha_('VOCÊ DECLARA', 1)}{folha_('A RECEITA RECEBE', 2)}{sinais}</div><div style='font-size:24px;font-weight:600;color:{BRAND_DEEP};margin-top:20px;text-align:center'>Valores de exemplo.</div>"
    s = [capa("suave", f"""<div class='eyebrow'>Imposto de Renda 2027</div>
<div class='h1' style='font-size:104px'>Malha fina: <span style='color:{BRAND_DEEP};white-space:nowrap'>4 números</span> que precisam bater.</div>
{linhas}""", 1, T)]

    pontos = "".join(f"<i style='display:block;width:38px;height:38px;border-radius:11px;background:{CORAL if i < 5 else CINZA_CLARO}'></i>" for i in range(100))
    s.append(slide("light", EXTRA + f"""
<div class='eyebrow'>Como funciona</div>
<div class='h2' style='font-size:76px'>A Receita compara o que você declara com o que recebe dos outros.</div>
<div class='visual' style='margin-top:40px'>{cartao(f'''<div style='display:flex;gap:34px;align-items:center'>
  <div style='display:grid;grid-template-columns:repeat(10,38px);gap:8px;flex:none'>{pontos}</div>
  <div><div class='big' style='font-size:120px;line-height:.95;color:{CORAL_FORTE}'>5%</div>
    <div style='font-size:29px;line-height:1.3;color:{MUTED};margin-top:12px'>das declarações de 2026 ficaram retidas: cerca de {num(float(RETIDAS_2026), 1)} milhões, de {num(float(ENTREGUES_2026))} milhões.</div></div></div>''', pad="34px 36px")}
{fonte("Receita Federal, balanço da declaração de 2026.")}</div>""", 2, T))
    s.append(numero(1, "Rendimentos.", "O total de cada informe, centavo por centavo. Férias e 13º entram.",
                    "O que está no informe de rendimentos de cada empresa", "Cada empresa que pagou você em 2026",
                    "Trabalhou em dois lugares no ano? São dois informes, e os dois entram.", T, 3))
    s.append(numero(2, "Imposto retido na fonte.", "O valor que já foi descontado do salário durante o ano.",
                    "O imposto retido que está no informe, sem arredondar", "A mesma empresa, no mesmo informe",
                    "É esse valor que vira restituição ou imposto a pagar: um número trocado muda o resultado.", T, 4))
    s.append(numero(3, "Despesas médicas.", "Só o que tem recibo ou nota, do titular e dos dependentes.",
                    "O que você pagou, menos o que o plano reembolsou", "Médicos, clínicas, hospitais e planos de saúde",
                    "O valor reembolsado pelo plano não é despesa sua: fica fora da dedução.", T, 5))
    s.append(numero(4, "Dependentes.", "Quem entra como dependente leva junto a própria renda.",
                    "O CPF e os rendimentos de cada dependente", "Quem pagou o dependente e a outra declaração da família",
                    "O mesmo dependente não pode aparecer em duas declarações.", T, 6))
    s.append(fechamento_verde("Confira os 4 antes de enviar.",
                              "Exporte o ano e compare com os informes. Exportar no timtimcash, no plano Grátis.", 7, T))
    return [sem_quebra(h) for h in s]


POSTS = {P01: post_01, P13: post_13, P17: post_17}
if __name__ == "__main__":
    gerar(POSTS, sys.argv[1:])
