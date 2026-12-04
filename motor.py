import math
from fpdf import FPDF


# ---------------------------------------------------------
# CALCULOS FINANCEIROS
# ---------------------------------------------------------

def calcular_vpl(taxa, fluxos):
    """Calcula o Valor Presente Líquido dos fluxos financeiros."""
    if not math.isfinite(taxa) or taxa <= -1:
        raise ValueError("A taxa de desconto deve ser superior a -100%.")

    if not fluxos:
        return 0.0

    return sum(
        fluxo / ((1 + taxa) ** periodo)
        for periodo, fluxo in enumerate(fluxos)
    )


def calcular_tir(fluxos):
    """
    Estima a Taxa Interna de Retorno por busca binária.
    Retorna None quando não encontra uma raiz no intervalo testado.
    """
    if not fluxos:
        return None

    if not all(math.isfinite(f) for f in fluxos):
        return None

    if not (
        any(f < 0 for f in fluxos)
        and any(f > 0 for f in fluxos)
    ):
        return None

    limite_inferior = -0.99
    limite_superior = 5.0

    try:
        vpl_inferior = calcular_vpl(limite_inferior, fluxos)
        vpl_superior = calcular_vpl(limite_superior, fluxos)
    except (ValueError, OverflowError):
        return None

    if abs(vpl_inferior) < 1e-8:
        return limite_inferior

    if abs(vpl_superior) < 1e-8:
        return limite_superior

    if vpl_inferior * vpl_superior > 0:
        return None

    for _ in range(250):
        meio = (limite_inferior + limite_superior) / 2

        try:
            vpl_meio = calcular_vpl(meio, fluxos)
        except (ValueError, OverflowError):
            return None

        if abs(vpl_meio) < 1e-8:
            return meio

        if vpl_inferior * vpl_meio < 0:
            limite_superior = meio
            vpl_superior = vpl_meio
        else:
            limite_inferior = meio
            vpl_inferior = vpl_meio

    return (limite_inferior + limite_superior) / 2


def calcular_payback(fluxos, taxa=0.0):
    """
    Estima o período de recuperação do investimento.
    Com taxa zero, calcula o payback simples.
    Com taxa positiva, calcula o payback descontado.
    """
    if not fluxos:
        return None

    if not math.isfinite(taxa) or taxa <= -1:
        raise ValueError("A taxa deve ser superior a -100%.")

    if not all(math.isfinite(f) for f in fluxos):
        return None

    acumulado = fluxos[0]

    if acumulado >= 0:
        return 0.0

    for ano in range(1, len(fluxos)):
        fluxo_descontado = fluxos[ano] / ((1 + taxa) ** ano)

        anterior = acumulado
        acumulado += fluxo_descontado

        if acumulado >= 0 and fluxo_descontado > 0:
            fracao = abs(anterior) / fluxo_descontado
            return (ano - 1) + fracao

    return None


# ---------------------------------------------------------
# FORMATACAO E CLASSIFICACAO
# ---------------------------------------------------------

def fmt_brl(valor):
    """Formata um valor numérico no padrão monetário brasileiro."""
    if valor is None:
        return "Não informado"

    return (
        f"R$ {valor:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


def classificar_resultado(vpl, tir, tma):
    """
    Apresenta uma classificação financeira indicativa.
    Não representa recomendação de compra ou garantia de retorno.
    """
    if vpl > 0 and tir is not None and tir * 100 > tma:
        return "Viabilidade indicativa"

    if vpl < 0:
        return "Desfavorável"

    return "Atenção"


# ---------------------------------------------------------
# FUNCOES AUXILIARES DO PDF
# ---------------------------------------------------------

def _texto_pdf(texto):
    """
    Mantém caracteres compatíveis com as fontes padrão do FPDF.
    Caracteres fora do conjunto Latin-1 são substituídos.
    """
    return str(texto).encode("latin-1", "replace").decode("latin-1")


def _valor(dados, chave, padrao="Não informado"):
    """Obtém um dado sem interromper a geração do relatório."""
    valor = dados.get(chave, padrao)

    if valor is None:
        return padrao

    return valor


def _percentual(valor, casas=2):
    """Formata percentuais com separador decimal brasileiro."""
    return f"{valor:.{casas}f}".replace(".", ",")


# ---------------------------------------------------------
# GERACAO DO RELATORIO PDF
# ---------------------------------------------------------

def gerar_pdf(d, vpl, tir, score, to_calc, to_max, chk):
    """Gera o relatório acadêmico de análise preliminar imobiliária."""

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.add_page()

    pdf.set_title("Relatório de Análise Preliminar Imobiliária")
    pdf.set_author("Paulo Kenato Gomes Francisco Carvalho")
    pdf.set_subject("Projeto acadêmico - Gestão em Negócios Imobiliários")

    largura = pdf.w - pdf.l_margin - pdf.r_margin

    def bloco(altura, texto, align="L", fill=False):
        """Imprime um bloco de texto respeitando as margens da página."""
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(
            largura,
            altura,
            _texto_pdf(texto),
            align=align,
            fill=fill,
        )

    def secao(titulo):
        pdf.ln(2)
        pdf.set_text_color(23, 54, 93)
        pdf.set_font("Helvetica", "B", 11)
        bloco(7, titulo)

    def texto_normal():
        pdf.set_text_color(35, 45, 58)
        pdf.set_font("Helvetica", "", 9.5)

    # Cabeçalho
    pdf.set_fill_color(23, 54, 93)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 13)
    bloco(10, "RELATÓRIO DE ANÁLISE IMOBILIÁRIA", "C", True)

    pdf.ln(2)
    pdf.set_text_color(90, 105, 120)
    pdf.set_font("Helvetica", "I", 9)
    bloco(6, "Inteligência para Decisões Imobiliárias", "C")
    bloco(6, "Gestão em Negócios Imobiliários | Projeto acadêmico", "C")
    bloco(6, "https://projetoinovadores.streamlit.app/", "C")

    pdf.ln(2)
    pdf.set_text_color(35, 45, 58)
    pdf.set_font("Helvetica", "B", 9)
    bloco(5.5, "Desenvolvedor: Paulo Kenato Gomes Francisco Carvalho")
    bloco(5.5, "Matrícula acadêmica: 01870493")

    # 1. Premissas
    secao("1. Premissas da simulação")
    texto_normal()

    valor_compra = _valor(d, "valor_compra", 0)
    perc_cartorio = _valor(d, "perc_cartorio", 0)
    custo_cartorio = valor_compra * perc_cartorio / 100

    premissas = [
        f"Imóvel: {_valor(d, 'nome_imovel')}",
        f"Valor de compra: {fmt_brl(valor_compra)}",
        (
            f"ITBI, escritura e registro: "
            f"{_percentual(perc_cartorio)}% "
            f"({fmt_brl(custo_cartorio)})"
        ),
        f"Reforma / regularização: {fmt_brl(_valor(d, 'custo_reforma', 0))}",
        f"Investimento inicial: {fmt_brl(_valor(d, 'inv_inicial', 0))}",
        f"Aluguel mensal estimado: {fmt_brl(_valor(d, 'aluguel_mensal', 0))}",
        f"Custos mensais estimados: {fmt_brl(_valor(d, 'custos_mensais', 0))}",
        (
            f"Horizonte: {_valor(d, 'prazo_anos')} anos | "
            f"TMA: {_percentual(_valor(d, 'tma', 0))}% a.a."
        ),
        f"Valor de revenda projetado: {fmt_brl(_valor(d, 'valor_revenda', 0))}",
    ]

    for linha in premissas:
        bloco(5.5, linha)

    # 2. Indicadores financeiros
    secao("2. Indicadores financeiros")
    texto_normal()

    tir_txt = (
        f"{_percentual(tir * 100)}% a.a."
        if tir is not None
        else "Não determinada"
    )

    indicadores = [
        f"Valor Presente Líquido (VPL): {fmt_brl(vpl)}",
        f"Taxa Interna de Retorno (TIR): {tir_txt}",
        f"Payback simples: {_valor(d, 'pb_simples_txt')}",
        f"Payback descontado: {_valor(d, 'pb_desc_txt')}",
        (
            "Resultado financeiro indicativo: "
            f"{classificar_resultado(vpl, tir, _valor(d, 'tma', 0))}"
        ),
    ]

    for linha in indicadores:
        bloco(5.5, linha)

    bloco(
        5.5,
        "Os indicadores representam estimativas calculadas a partir "
        "dos valores e das premissas informados na simulação.",
    )

    # 3. Checklist
    secao("3. Checklist informado pelo usuário")
    texto_normal()

    bloco(5.5, f"Itens marcados como conferidos: {_percentual(score, 1)}%")
    bloco(
        5.5,
        f"Taxa de ocupação calculada: {_percentual(to_calc, 1)}%",
    )
    bloco(
        5.5,
        f"Limite de ocupação informado: {_percentual(to_max, 1)}%",
    )

    bloco(
        5.5,
        "A comparação entre a taxa calculada e o limite informado "
        "é apenas matemática. O limite precisa ser confirmado na "
        "legislação municipal aplicável ou com profissional competente.",
    )

    for item in chk:
        status = "[CONFERIDO]" if item.get("ok", False) else "[NÃO MARCADO]"
        categoria = item.get("categoria", "Geral")
        descricao = item.get("item", "Item sem descrição")

        bloco(5.5, f"{status} ({categoria}) {descricao}")

    # 4. Limitações
    secao("4. Premissas e limitações")
    texto_normal()

    limitacoes = [
        "O relatório é uma ferramenta acadêmica de apoio à análise preliminar.",
        (
            "Os resultados dependem da qualidade e da precisão dos dados "
            "informados pelo usuário."
        ),
        (
            "A simulação não considera automaticamente vacância, impostos, "
            "custos de venda, financiamento, inflação ou despesas extraordinárias."
        ),
        (
            "As projeções de aluguel e revenda são estimativas e não garantem "
            "renda, valorização ou liquidez do imóvel."
        ),
        (
            "O checklist registra informações declaradas pelo usuário. "
            "Não certifica autenticidade documental nem regularidade jurídica "
            "ou urbanística."
        ),
        (
            "A aplicação não realiza consultas automáticas a cartórios, "
            "prefeituras ou bases oficiais."
        ),
    ]

    for item in limitacoes:
        bloco(5.5, f"- {item}")

    # 5. Orientação profissional
    secao("5. Orientação profissional")
    texto_normal()

    bloco(
        5.5,
        "Antes de tomar uma decisão, recomenda-se buscar avaliação de "
        "mercado e intermediação de corretor de imóveis habilitado. "
        "Questões jurídicas devem ser analisadas por advogado. "
        "Aspectos técnicos e urbanísticos devem ser verificados com "
        "engenheiro, arquiteto e/ou órgão municipal competente.",
    )

    # Rodapé institucional
    pdf.ln(3)
    pdf.set_fill_color(238, 244, 250)
    pdf.set_text_color(23, 54, 93)
    pdf.set_font("Helvetica", "B", 10)
    bloco(7, "IMPORTANTE: ANÁLISE PRELIMINAR, NÃO CERTIFICAÇÃO", "C", True)

    pdf.set_text_color(45, 58, 72)
    pdf.set_font("Helvetica", "", 8.5)
    bloco(
        5,
        "Este documento não substitui avaliação profissional, "
        "conferência de documentos, consulta à legislação vigente "
        "ou orientação jurídica. A classificação financeira não "
        "constitui recomendação de compra ou investimento.",
    )

    # Retorno em bytes para compatibilidade com st.download_button
    resultado = pdf.output()

    if isinstance(resultado, str):
        return resultado.encode("latin-1")

    return bytes(resultado)
    
