from fpdf import FPDF


def calcular_vpl(taxa, fluxos):
    """Calcula o Valor Presente Líquido dos fluxos anuais."""
    if taxa <= -1:
        raise ValueError("A taxa de desconto deve ser superior a -100%.")
    return sum(fc / ((1 + taxa) ** t) for t, fc in enumerate(fluxos))


def calcular_tir(fluxos):
    """Calcula a TIR por busca binária quando há uma raiz no intervalo testado."""
    if not fluxos or not (any(f < 0 for f in fluxos) and any(f > 0 for f in fluxos)):
        return None

    lo, hi = -0.99, 5.0
    flo = calcular_vpl(lo, fluxos)
    fhi = calcular_vpl(hi, fluxos)
    if flo * fhi > 0:
        return None

    for _ in range(250):
        mid = (lo + hi) / 2
        fmid = calcular_vpl(mid, fluxos)
        if abs(fmid) < 1e-8:
            return mid
        if flo * fmid < 0:
            hi = mid
        else:
            lo, flo = mid, fmid
    return (lo + hi) / 2


def calcular_payback(fluxos, taxa=0.0):
    """Estima o payback interpolando o período de recuperação."""
    acumulado = fluxos[0]
    if acumulado >= 0:
        return 0.0

    for ano in range(1, len(fluxos)):
        fluxo_descontado = fluxos[ano] / ((1 + taxa) ** ano)
        anterior = acumulado
        acumulado += fluxo_descontado
        if acumulado >= 0 and fluxo_descontado > 0:
            return (ano - 1) + abs(anterior) / fluxo_descontado
    return None


def fmt_brl(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def classificar_resultado(vpl, tir, tma):
    if vpl > 0 and tir is not None and tir * 100 > tma:
        return "Viabilidade indicativa"
    if vpl < 0:
        return "Desfavorável"
    return "Atenção"


def _texto_pdf(texto):
    """Converte texto para o conjunto de caracteres suportado pela fonte Helvetica padrão."""
    return str(texto).encode("latin-1", "replace").decode("latin-1")


def gerar_pdf(d, vpl, tir, score, to_calc, to_max, chk):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.add_page()
    largura = pdf.w - pdf.l_margin - pdf.r_margin

    def bloco(altura, texto, align="L", fill=False):
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(
            largura, altura, _texto_pdf(texto),
            align=align, fill=fill,
        )

    pdf.set_fill_color(23, 54, 93)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 13)
    bloco(9, "RELATORIO DE VIABILIDADE IMOBILIARIA", "C", True)
    pdf.ln(2)

    pdf.set_text_color(90, 105, 120)
    pdf.set_font("Helvetica", "I", 9)
    bloco(6, "Gestao em Negocios Imobiliarios | Projeto academico", "C")
    bloco(6, "Aplicacao: https://projetoinovadores.streamlit.app/", "C")
    pdf.ln(3)

    pdf.set_text_color(23, 54, 93)
    pdf.set_font("Helvetica", "B", 11)
    bloco(7, "1. Premissas da simulacao")
    pdf.set_text_color(35, 45, 58)
    pdf.set_font("Helvetica", "", 9.5)
    premissas = [
        f"Imovel: {d['nome_imovel']}",
        f"Valor de compra: {fmt_brl(d['valor_compra'])}",
        f"ITBI, escritura e registro: {d['perc_cartorio']:.2f}% ({fmt_brl(d['valor_compra'] * d['perc_cartorio'] / 100)})",
        f"Reforma / regularizacao: {fmt_brl(d['custo_reforma'])}",
        f"Investimento inicial: {fmt_brl(d['inv_inicial'])}",
        f"Aluguel mensal estimado: {fmt_brl(d['aluguel_mensal'])}",
        f"Custos mensais estimados: {fmt_brl(d['custos_mensais'])}",
        f"Horizonte: {d['prazo_anos']} anos | TMA: {d['tma']:.2f}% a.a.",
        f"Valor de revenda projetado: {fmt_brl(d['valor_revenda'])}",
    ]
    for linha in premissas:
        bloco(5.5, linha)

    pdf.ln(2)
    pdf.set_text_color(23, 54, 93)
    pdf.set_font("Helvetica", "B", 11)
    bloco(7, "2. Indicadores financeiros")
    pdf.set_text_color(35, 45, 58)
    pdf.set_font("Helvetica", "", 9.5)
    tir_txt = f"{tir * 100:.2f}% a.a." if tir is not None else "Nao determinada"
    for linha in [
        f"VPL: {fmt_brl(vpl)}",
        f"TIR: {tir_txt}",
        f"Payback simples: {d['pb_simples_txt']}",
        f"Payback descontado: {d['pb_desc_txt']}",
        f"Resultado financeiro: {classificar_resultado(vpl, tir, d['tma'])}",
    ]:
        bloco(5.5, linha)

    pdf.ln(2)
    pdf.set_text_color(23, 54, 93)
    pdf.set_font("Helvetica", "B", 11)
    bloco(7, "3. Checklist informado pelo usuario")
    pdf.set_text_color(35, 45, 58)
    pdf.set_font("Helvetica", "", 9.5)
    bloco(5.5, f"Itens marcados como conferidos: {score:.0f}%")
    bloco(5.5, f"Taxa de ocupacao calculada: {to_calc:.1f}% | Limite informado: {to_max:.1f}%")
    for item in chk:
        status = "[CONFERIDO]" if item["ok"] else "[NAO MARCADO]"
        bloco(5, f"{status} ({item['categoria']}) {item['item']}")

    pdf.ln(3)
    pdf.set_fill_color(238, 244, 250)
    pdf.set_text_color(23, 54, 93)
    pdf.set_font("Helvetica", "B", 10)
    bloco(7, "RESSALVA IMPORTANTE", "C", True)
    pdf.set_text_color(45, 58, 72)
    pdf.set_font("Helvetica", "", 8.5)
    bloco(
        5,
        "Relatorio gerado por ferramenta academica de apoio. Os resultados dependem das "
        "premissas informadas e nao consideram automaticamente vacancia, impostos, custos "
        "de venda, financiamento ou despesas extraordinarias. O checklist nao certifica "
        "regularidade juridica ou urbanistica. Confirme documentos e parametros com os "
        "orgaos e profissionais competentes."
    )

    resultado = pdf.output()
    if isinstance(resultado, str):
        return resultado.encode("latin-1")
    return bytes(resultado)
