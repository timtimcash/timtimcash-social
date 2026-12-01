# -*- coding: utf-8 -*-
"""Quinta 10/12/2026 · carrossel "O preço do dinheiro emprestado" (educação, crédito, capa verde suave). Equipe dc1.
Artes: saida/2026-12-10_o-preco-do-dinheiro-emprestado/01.jpg a 07.jpg, geradas por equipes/dc1/posts.py (post_juros).
Taxas: Banco Central, estatísticas monetárias e de crédito, outubro de 2026 (o mês mais recente publicado em 01/12/2026; nota
à imprensa de 27/11/2026), taxas médias de juros das novas operações para pessoa física. Valores lidos nas séries SGS
(api.bcb.gov.br) em 01/12/2026, cada um conferido entre a série ao mês e a série ao ano; nomes das séries
conferidos em dadosabertos.bcb.gov.br:
  rotativo do cartão 15,19% a.m. (SGS 25477) e 445,99% a.a. (22022) · parcelado do cartão 9,42% (25478) e 194,68% (22023) ·
  cheque especial 7,42% (25463) e 136,14% (20741) · crédito pessoal não consignado 6,54% (25464) e 113,76% (20742) ·
  consignado setor privado 3,72% (25466) e 54,93% (20744) · aquisição de veículos 1,97% (25471) e 26,32% (20749) ·
  consignado setor público 1,77% (25467) e 23,37% (20745) · consignado INSS 1,76% (25468) e 23,31% (20746) ·
  imobiliário com taxas de mercado, crédito direcionado, 1,10% (25497) e 14,05% (20772).
ATENÇÃO: os dados de setembro saem no fim de outubro e os de outubro no fim de novembro; antes de agendar, conferir se o
revisor quer atualizar para o mês mais novo (as contas do post dependem destas taxas).
Contas (assert em posts.py): 445,99 ÷ 14,05 = 31,2 ("31 vezes"); R$ 1.000 por 12 meses sem pagamentos: R$ 1.140,50 no
imobiliário e R$ 5.459,90 no rotativo pela taxa, limitado a R$ 2.000 pelo teto (diferença de R$ 859,50 mesmo com o teto);
12 × 6,54% = 78,48%, 12 × 7,42% = 89,04%, 12 × 15,19% = 182,28%; crédito pessoal: R$ 1.000 em 12 parcelas iguais a 6,54% a.m.
(tabela Price, sem IOF e tarifas) = 12 × R$ 122,83 = R$ 1.473,96.
Tela real em saida/2026-12-10_o-preco-do-dinheiro-emprestado/telas/, capturada por equipes/dc1/captura.py na conta de base
build 2026-11-20.9 (a tela foi capturada de novo em 01/12/2026, com a parcela da taxa de outubro), relógio em 10/12/2026 10:00: "Nova transação" preenchida e fechada sem salvar."""

POST = {
    "pasta": "2026-12-10_o-preco-do-dinheiro-emprestado",
    "tipo": "carrossel",
    "plataforma": "Instagram",
    "formato": "Carrossel de 7 imagens no feed (1080 × 1350, 4:5)",
    "formato_curto": "Carrossel de 7 imagens",
    "tema": "O preço do dinheiro emprestado: as taxas médias de juros para pessoa física em outubro de 2026 (Banco Central), do rotativo do cartão ao imobiliário, a diferença em reais, os tetos do rotativo e do cheque especial e como lançar um empréstimo parcelado",
    "pilar": "Educação · crédito, com fonte oficial e produto",
    "data_longa": "quinta-feira, 10 de dezembro de 2026",
    "data_curta": "quinta-feira, 10/12/2026",
    "data_mockup": "10 de dezembro",
    "hora": "10h00",
    "iso": "2026-12-10T10:00:00",
    "slides": [
        "Capa (fundo verde suave) · JUROS DO CRÉDITO · O preço do dinheiro emprestado. · Nove barras horizontais com o comprimento das taxas médias ao ano de outubro de 2026, da maior para a menor: a primeira, em coral, ocupa a largura toda, “445,99% ao ano”; as sete do meio, em verde escuro, cada vez menores; a última, verde e mínima, “14,05%”.",
        "TAXA MÉDIA AO ANO · OUTUBRO DE 2026 · A mais cara é 31 vezes a mais barata. · Ranking em barras, pessoa física, com a taxa ao mês embaixo de cada nome: Rotativo do cartão 445,99% (15,19% ao mês); Parcelado do cartão 194,68% (9,42%); Cheque especial 136,14% (7,42%); Crédito pessoal 113,76% (6,54%); Consignado privado 54,93% (3,72%); Veículos 26,32% (1,97%); Consignado público 23,37% (1,77%); Consignado INSS 23,31% (1,76%); Imobiliário 14,05% (1,10%). · Nota: Pessoa física, outubro de 2026. Banco Central, nota de 27/11/2026. Imobiliário: taxas de mercado.",
        "AO MÊS E AO ANO · Ao mês parece pouco. No ano, não. · Os juros de um mês entram na dívida do mês seguinte. · Três linhas: Crédito pessoal, 6,54% ao mês → 113,76% ao ano, e não 12 × 6,54% = 78,48%; Cheque especial, 7,42% ao mês → 136,14% ao ano, e não 12 × 7,42% = 89,04%; Rotativo do cartão, 15,19% ao mês → 445,99% ao ano, e não 12 × 15,19% = 182,28%. · Nota: Taxas médias de outubro de 2026, pessoa física (Banco Central).",
        "R$ 1.000 POR 12 MESES · O mais barato e o mais caro, em reais. · Sem pagar nada no meio, só com os juros de cada taxa média. · Imobiliário, 14,05% ao ano: R$ 1.140,50 (a dívida de R$ 1.000 em preto e os juros em verde). Rotativo, 445,99% ao ano: pela taxa, R$ 5.459,90 (riscado); a barra para no teto de R$ 2.000 (a dívida em preto, os juros até o teto em coral e, listrado, o que o teto corta). Mesmo com o teto, o rotativo custa a mais R$ 859,50. · Nota: Conta simples: só juros, sem IOF e tarifas. No contrato, compare o CET, que soma tudo (Res. CMN 4.881/2020).",
        "OS TETOS · Dois limites que já estão na lei. · Rotativo e parcelamento da fatura: R$ 1.000 de dívida viram, no máximo, R$ 2.000 (juros e encargos, somados, até o valor da dívida · desde 3/1/2024 · Lei 14.690/2023, art. 28). Cheque especial: 8% ao mês, no máximo; régua com a média de outubro de 2026, 7,42%, perto do teto de 8% (desde 6/1/2020 · Res. CMN 4.765/2019, art. 3º).",
        "NO TIMTIMCASH · Lance o total. As parcelas aparecem mês a mês. · Em “Dívidas e empréstimos”, com Recorrência “Parcelada”, cada parcela fica em Pendentes no mês dela. · Exemplo: R$ 1.000 no crédito pessoal, à taxa média (6,54% ao mês), em 12 parcelas: 12 × R$ 122,83 = R$ 1.473,96. · Tela real de “Nova transação” no celular, relógio em 10/12/2026: Despesa; Valor R$ 1.473,96; Data 10/01/2027; “Marcar como pago” desligado; Categoria Dívidas e empréstimos; Pago via Conta corrente; “Empréstimo pessoal”; Recorrência Parcelada; Nº parcelas 12; A cada Meses; “12× de R$ 122,83 · mensal”. · Nota: Tela real do timtimcash, com dados de exemplo.",
        "Fechamento (fundo verde) · Antes de assinar, faça a conta inteira. · Dívidas e empréstimos no timtimcash. No plano Grátis, no computador ou no celular. · Botão: Link na bio.",
    ],
    "legenda": (
        "O mesmo R$ 1.000 emprestado pode custar pouco ou muito. Depende da linha de crédito.\n\n"
        "Em outubro de 2026, segundo o Banco Central, a taxa média para pessoa física foi de 445,99% ao ano no rotativo do cartão e de 14,05% ao ano no imobiliário: 31 vezes de diferença. No meio, o parcelado do cartão (194,68%), o cheque especial (136,14%), o crédito pessoal (113,76%), os veículos (26,32%) e o consignado (de 23,31% a 54,93%).\n\n"
        "Ao mês parece pouco: 6,54% ao mês no crédito pessoal são 113,76% ao ano. R$ 1.000 por 12 meses, sem pagar nada, viram R$ 1.140,50 no imobiliário. No rotativo, a lei põe um teto: no máximo R$ 2.000. O cheque especial tem teto de 8% ao mês.\n\n"
        "No timtimcash, lance o total do empréstimo em Dívidas e empréstimos, com a Recorrência Parcelada: cada parcela aparece em Pendentes no mês dela.\n\n"
        "Tela real do timtimcash, com dados de exemplo.\n\n"
        "Fontes: Banco Central (outubro de 2026); Lei 14.690/2023; Res. CMN 4.765/2019.\n\n"
        "Acesse pelo navegador, no computador ou no celular: timtimcash.com\n\n"
        "#juros #credito #educacaofinanceira #financaspessoais #timtimcash"
    ),
    "justificativa": [
        ("Por que agora", "Dezembro concentra gastos de fim de ano e a tentação do crédito fácil (cheque especial, rotativo, parcelamentos). Mostrar o preço de cada linha antes das compras ajuda a escolher, ou a evitar, a dívida mais cara."),
        ("O que desperta interesse", "Um ranking visual com números oficiais, em que a barra do rotativo é 31 vezes a do imobiliário, e a conta simples que traduz porcentagens em reais."),
        ("Benefício para o público", "Entende a diferença entre taxa ao mês e ao ano, sabe quais linhas costumam ser mais caras e mais baratas, conhece os tetos do rotativo e do cheque especial e aprende a comparar pelo CET."),
        ("Como contribui para o perfil", "Reforça o pilar de educação com fonte oficial (Banco Central, com as séries SGS) e mostra, em tela real, como acompanhar um empréstimo parcelado no timtimcash, sem recomendar banco nem produto."),
    ],
    "alt": [
        "Juros do crédito. O preço do dinheiro emprestado. Nove barras horizontais, da maior para a menor, com as taxas médias ao ano de outubro de 2026: a primeira, em coral, ocupa a largura toda, 445,99% ao ano; as do meio, em verde escuro, vão diminuindo; a última é mínima, 14,05%.",
        "Taxa média ao ano de outubro de 2026, pessoa física: a mais cara é 31 vezes a mais barata. Ranking: rotativo do cartão, 445,99% ao ano, 15,19% ao mês; parcelado do cartão, 194,68%; cheque especial, 136,14%; crédito pessoal, 113,76%; consignado privado, 54,93%; veículos, 26,32%; consignado público, 23,37%; consignado do INSS, 23,31%; imobiliário, 14,05% ao ano, 1,10% ao mês. Fonte: Banco Central.",
        "Ao mês parece pouco. No ano, não: os juros de um mês entram na dívida do mês seguinte. Crédito pessoal: 6,54% ao mês são 113,76% ao ano, e não 78,48%. Cheque especial: 7,42% ao mês são 136,14% ao ano, e não 89,04%. Rotativo do cartão: 15,19% ao mês são 445,99% ao ano, e não 182,28%.",
        "R$ 1.000 por 12 meses: o mais barato e o mais caro, em reais, sem pagar nada no meio e só com os juros. No imobiliário, a 14,05% ao ano, viram R$ 1.140,50. No rotativo, a 445,99% ao ano, a taxa levaria a R$ 5.459,90, mas o teto da lei para a conta em R$ 2.000. Mesmo com o teto, o rotativo custa R$ 859,50 a mais. Conta simples, sem IOF e tarifas; no contrato, compare o CET.",
        "Os tetos: dois limites que já estão na lei. Rotativo e parcelamento da fatura: R$ 1.000 de dívida viram, no máximo, R$ 2.000, porque juros e encargos, somados, não passam do valor da dívida, desde janeiro de 2024. Cheque especial: no máximo 8% ao mês, desde janeiro de 2020; a média de outubro de 2026 foi de 7,42%, perto do teto.",
        "No timtimcash: lance o total, e as parcelas aparecem mês a mês. Em Dívidas e empréstimos, com recorrência Parcelada, cada parcela fica em Pendentes no mês dela. Exemplo: R$ 1.000 no crédito pessoal, à taxa média de 6,54% ao mês, em 12 parcelas de R$ 122,83, R$ 1.473,96 no total. Tela real do formulário Nova transação no celular, com dados de exemplo: despesa de R$ 1.473,96, data 10 de janeiro de 2027, categoria Dívidas e empréstimos, descrição Empréstimo pessoal, parcelada em 12 meses, 12 vezes de R$ 122,83.",
        "Antes de assinar, faça a conta inteira. Dívidas e empréstimos no timtimcash. No plano Grátis, no computador ou no celular. Link na bio.",
    ],
    "fontes": [
        ("Banco Central · Estatísticas monetárias e de crédito, nota à imprensa de 27/11/2026 (outubro de 2026)", "https://aprendervalor.bcb.gov.br/content/estatisticas/hist_estatisticasmonetariascredito/202611_Texto_de_estatisticas_monetarias_e_de_credito.pdf"),
        ("Banco Central · SGS 22022 (% a.a.) e 25477 (% a.m.), rotativo do cartão, pessoa física: 445,99% e 15,19% em outubro de 2026 (lido em 01/12/2026)", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.22022/dados/ultimos/1?formato=json"),
        ("Banco Central · SGS 22023 e 25478, parcelado do cartão: 194,68% e 9,42%", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.22023/dados/ultimos/1?formato=json"),
        ("Banco Central · SGS 20741 e 25463, cheque especial: 136,14% e 7,42%", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.20741/dados/ultimos/1?formato=json"),
        ("Banco Central · SGS 20742 e 25464, crédito pessoal não consignado: 113,76% e 6,54%", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.20742/dados/ultimos/1?formato=json"),
        ("Banco Central · SGS 20744 e 25466, consignado para trabalhadores do setor privado: 54,93% e 3,72%", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.20744/dados/ultimos/1?formato=json"),
        ("Banco Central · SGS 20749 e 25471, aquisição de veículos: 26,32% e 1,97%", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.20749/dados/ultimos/1?formato=json"),
        ("Banco Central · SGS 20745 e 25467, consignado para trabalhadores do setor público: 23,37% e 1,77%", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.20745/dados/ultimos/1?formato=json"),
        ("Banco Central · SGS 20746 e 25468, consignado para aposentados e pensionistas do INSS: 23,31% e 1,76%", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.20746/dados/ultimos/1?formato=json"),
        ("Banco Central · SGS 20772 e 25497, financiamento imobiliário com taxas de mercado (crédito direcionado): 14,05% e 1,10%", "https://api.bcb.gov.br/dados/serie/bcdata.sgs.20772/dados/ultimos/1?formato=json"),
        ("Banco Central · Dados abertos, descrição das séries (exemplo: SGS 25464, crédito pessoal não consignado, % ao mês)", "https://dadosabertos.bcb.gov.br/dataset/25464-taxa-media-mensal-de-juros-das-operacoes-de-credito-com-recursos-livres---pessoas-fisicas---c"),
        ("Planalto · Lei nº 14.690/2023, art. 28, § 1º (juros e encargos do rotativo e do parcelamento da fatura limitados ao valor original da dívida)", "https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14690.htm"),
        ("Banco Central · Resolução CMN nº 4.549/2017, arts. 1º, 2º e 2º-A a 2º-D (rotativo até a fatura seguinte; parcelamento; teto pela Res. CMN 5.112/2023)", "https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50330/Res_4549_v2_L.pdf"),
        ("Banco Central · Resolução CMN nº 4.765/2019, art. 3º (teto de 8% ao mês no cheque especial)", "https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50875/Res_4765_v2_P.pdf"),
        ("Banco Central · Resolução CMN nº 4.881/2020, arts. 3º, 4º e 7º (CET: juros, tarifas, tributos, seguros e outras despesas, em taxa anual, informado antes da contratação)", "https://www.bcb.gov.br/content/estabilidadefinanceira/especialnor/Resolu%C3%A7%C3%A3o4881.pdf"),
    ],
    "telas": [
        "telas/celular-nova-despesa-parcelada-10-12.png · “Nova transação” (botão + da Visão geral) no celular, relógio em 10/12/2026 10:00, build 2026-11-20.9, conta de exemplo (390 × 1500 em escala 3), capturada de novo em 01/12/2026, preenchida pela interface e fechada sem salvar: Despesa; Valor R$ 1.473,96; Data 10/01/2027; o interruptor “Já foi pago” tocado e desligado (“Marcar como pago · Fica como pendente até você confirmar”); Categoria “Dívidas e empréstimos”; Pago via Conta corrente; descrição “Empréstimo pessoal”; Recorrência “Parcelada”; Nº parcelas 12; A cada Meses; resumo “12× de R$ 122,83 · mensal” · slide 6 (recorte do valor ao resumo das parcelas)",
    ],
}


# ---- Revisão de 30/11/2026, para gerar mais engajamento: um convite no fim da legenda (pergunta ou envio), as Calculadoras
# onde a conta cabe e, nos Reels, gancho e trilha. As mudanças ficam num lugar só: dez_v2.py, na pasta do avulso de 30/11.
# Quem refizer este post (números novos) mexe no POST acima; o convite entra sozinho aqui embaixo.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..", "avulsos",
                                  "2026-11-30_crescimento-lote1"))
from dez_v2 import aplicar as _aplicar  # noqa: E402
POST = _aplicar(POST["pasta"], POST)
