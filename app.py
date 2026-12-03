import io
import pandas as pd
import streamlit as st
from fpdf import FPDF
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# ---------------------------------------------------------
# CONFIGURAÇÃO DA PÁGINA
# ---------------------------------------------------------
st.set_page_config(
    page_title="Viabilidade & Regularização Imobiliária",
    page_icon="🏠",
    layout="wide",
)

# ---------------------------------------------------------
# FUNÇÕES FINANCEIRAS (SEM DEPENDÊNCIAS PESADAS)
# ---------------------------------------------------------
def calcular_vpl(taxa_anual: float, fluxos: list[float]) -> float:
    return sum(fc / ((1 + taxa_anual) ** t) for t, fc in enumerate(fluxos))


def calcular_tir(fluxos: list[float]) -> float | None:
    if all(f >= 0 for f in fluxos) or all(f <= 0 for f in fluxos):
        return None
    low, high = -0.99, 5.0
    f_low = calcular_vpl(low, fluxos)
    f_high = calcular_vpl(high, fluxos)
    if f_low * f_high > 0:
        return None
    for _ in range(200):
        mid = (low + high) / 2
        f_mid = calcular_vpl(mid, fluxos)
        if abs(f_mid) < 1e-7:
            return mid
        if f_low * f_mid < 0:
            high = mid
            f_high = f_mid
        else:
            low = mid
            f_low = f_mid
    return (low + high) / 2


def calcular_payback(fluxos: list[float], taxa_anual: float = 0.0) -> float | None:
    acumulado = fluxos[0]
    if acumulado >= 0:
        return 0.0
    for t in range(1, len(fluxos)):
        fc_ajustado = fluxos[t] / ((1 + taxa_anual) ** t)
        anterior = acumulado
        acumulado += fc_ajustado
        if acumulado >= 0 and fc_ajustado > 0:
            fracao = abs(anterior) / fc_ajustado
            return (t - 1) + fracao
    return None


def fmt_brl(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def limpar_latin1(texto: str) -> str:
    return texto.encode("latin-1", "replace").decode("latin-1")


# ---------------------------------------------------------
# GERADOR DE PLANILHA EXCEL (.XLSX) COM FÓRMULAS NATIVAS
# ---------------------------------------------------------
def gerar_excel(dados: dict, fluxos: list[float], checklist_itens: list[dict], taxa_ocup_calc: float, taxa_ocup_max: float) -> bytes:
    wb = openpyxl.Workbook()

    # Estilos
    azul_escuro = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    azul_claro = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    verde_claro = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
    f_titulo = Font(name="Arial", size=13, bold=True, color="FFFFFF")
    f_sub = Font(name="Arial", size=11, bold=True, color="1F4E78")
    f_bold = Font(name="Arial", size=10, bold=True)
    f_norm = Font(name="Arial", size=10)
    borda = Border(
        left=Side(style="thin", color="BFBFBF"),
        right=Side(style="thin", color="BFBFBF"),
        top=Side(style="thin", color="BFBFBF"),
        bottom=Side(style="thin", color="BFBFBF"),
    )

    # --- ABA 1: VIABILIDADE FINANCEIRA ---
    ws1 = wb.active
    ws1.title = "Viabilidade Financeira"

    ws1.merge_cells("A1:D1")
    ws1["A1"] = "MODELO PRÁTICO DE VIABILIDADE ECONÔMICO-FINANCEIRA IMOBILIÁRIA"
    ws1["A1"].font = f_titulo
    ws1["A1"].fill = azul_escuro
    ws1["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 28

    # Premissas
    ws1["A3"] = "PREMISSAS DO INVESTIMENTO"
    ws1["A3"].font = f_sub
    premissas = [
        ("Valor de Compra do Imóvel (R$)", dados["valor_compra"], "#,##0.00"),
        ("ITBI e Custos Cartorários (%)", dados["perc_cartorio"] / 100, "0.00%"),
        ("Custo de Reforma / Regularização (R$)", dados["custo_reforma"], "#,##0.00"),
        ("Aluguel Mensal Estimado (R$)", dados["aluguel_mensal"], "#,##0.00"),
        ("Custos Mensais: IPTU / Manutenção (R$)", dados["custos_mensais"], "#,##0.00"),
        ("Prazo da Análise (anos)", dados["prazo_anos"], "0"),
        ("Valor de Revenda Estimado no Final (R$)", dados["valor_revenda"], "#,##0.00"),
        ("TMA - Taxa Mínima de Atratividade (% a.a.)", dados["tma"] / 100, "0.00%"),
    ]
    for idx, (label, val, num_fmt) in enumerate(premissas, start=4):
        ws1[f"A{idx}"] = label
        ws1[f"A{idx}"].font = f_norm
        ws1[f"A{idx}"].border = borda
        ws1[f"B{idx}"] = val
        ws1[f"B{idx}"].font = f_bold
        ws1[f"B{idx}"].number_format = num_fmt
        ws1[f"B{idx}"].border = borda

    # Fluxo de Caixa
    linha_cab_fc = 14
    ws1[f"A{linha_cab_fc - 1}"] = "FLUXO DE CAIXA PROJETADO"
    ws1[f"A{linha_cab_fc - 1}"].font = f_sub

    cabecalhos_fc = ["Ano", "Descrição", "Fluxo de Caixa (R$)", "Fluxo Acumulado (R$)"]
    for col_i, texto in enumerate(cabecalhos_fc, start=1):
        cell = ws1.cell(row=linha_cab_fc, column=col_i, value=texto)
        cell.font = f_bold
        cell.fill = azul_claro
        cell.border = borda
        cell.alignment = Alignment(horizontal="center")

    linha_inicio_fc = linha_cab_fc + 1
    for t, fc in enumerate(fluxos):
        r = linha_inicio_fc + t
        desc = "Investimento Inicial (Compra + ITBI/Cartório + Reforma)" if t == 0 else (
            "Aluguel Líquido Anual + Valor de Revenda" if t == len(fluxos) - 1 else "Aluguel Líquido Anual"
        )
        ws1.cell(row=r, column=1, value=t).alignment = Alignment(horizontal="center")
        ws1.cell(row=r, column=2, value=desc)
        c_fc = ws1.cell(row=r, column=3, value=round(fc, 2))
        c_fc.number_format = "#,##0.00"
        c_acum = ws1.cell(row=r, column=4)
        c_acum.value = f"=C{r}" if t == 0 else f"=D{r-1}+C{r}"
        c_acum.number_format = "#,##0.00"
        for col_i in range(1, 5):
            ws1.cell(row=r, column=col_i).font = f_norm
            ws1.cell(row=r, column=col_i).border = borda

    linha_fim_fc = linha_inicio_fc + len(fluxos) - 1

    # Indicadores com fórmulas nativas Excel (NPV/IRR são traduzidas automaticamente para VPL/TIR)
    r_ind = linha_fim_fc + 2
    ws1[f"A{r_ind}"] = "INDICADORES DE VIABILIDADE (FÓRMULAS AUTOMÁTICAS)"
    ws1[f"A{r_ind}"].font = f_sub

    indicadores_excel = [
        ("Investimento Total Inicial (R$)", f"=-C{linha_inicio_fc}", "#,##0.00"),
        ("VPL - Valor Presente Líquido (R$)", f"=NPV(B11,C{linha_inicio_fc+1}:C{linha_fim_fc})+C{linha_inicio_fc}", "#,##0.00"),
        ("TIR - Taxa Interna de Retorno (% a.a.)", f"=IRR(C{linha_inicio_fc}:C{linha_fim_fc})", "0.00%"),
        ("Payback Simples (anos)", dados["pb_simples_txt"], "@"),
        ("Payback Descontado (anos)", dados["pb_desc_txt"], "@"),
        ("Parecer Financeiro", f'=IF(B{r_ind+2}>0,"VIÁVEL (VPL > 0)","INVIÁVEL (VPL <= 0)")', "@"),
    ]
    for offset, (lbl, formula, fmt) in enumerate(indicadores_excel, start=1):
        rr = r_ind + offset
        ws1[f"A{rr}"] = lbl
        ws1[f"A{rr}"].font = f_bold
        ws1[f"A{rr}"].fill = verde_claro
        ws1[f"A{rr}"].border = borda
        ws1[f"B{rr}"] = formula
        ws1[f"B{rr}"].font = f_bold
        ws1[f"B{rr}"].number_format = fmt
        ws1[f"B{rr}"].fill = verde_claro
        ws1[f"B{rr}"].border = borda

    for col_letra, largura in [("A", 42), ("B", 44), ("C", 22), ("D", 22)]:
        ws1.column_dimensions[col_letra].width = largura

    # --- ABA 2: CHECKLIST PLANO DIRETOR & REGULARIZAÇÃO ---
    ws2 = wb.create_sheet(title="Checklist Regularização")
    ws2.merge_cells("A1:C1")
    ws2["A1"] = "CHECKLIST DE REGULARIZAÇÃO DOCUMENTAL E PLANO DIRETOR"
    ws2["A1"].font = f_titulo
    ws2["A1"].fill = azul_escuro
    ws2["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 28

    for col_i, h in enumerate(["Categoria", "Item de Verificação", "Situação"], start=1):
        c = ws2.cell(row=3, column=col_i, value=h)
        c.font = f_bold
        c.fill = azul_claro
        c.border = borda

    for idx, item in enumerate(checklist_itens, start=4):
        ws2.cell(row=idx, column=1, value=item["categoria"]).border = borda
        ws2.cell(row=idx, column=2, value=item["item"]).border = borda
        c_st = ws2.cell(row=idx, column=3, value="REGULAR / OK" if item["ok"] else "PENDENTE / VERIFICAR")
        c_st.font = f_bold
        c_st.border = borda

    r_to = len(checklist_itens) + 5
    ws2[f"A{r_to}"] = "Taxa de Ocupação Calculada"
    ws2[f"B{r_to}"] = f"{taxa_ocup_calc:.1f}% (Limite do Plano Diretor: {taxa_ocup_max:.1f}%)"
    ws2[f"C{r_to}"] = "CONFORME" if taxa_ocup_calc <= taxa_ocup_max else "ACIMA DO LIMITE"
    for col_i in range(1, 4):
        ws2.cell(row=r_to, column=col_i).font = f_bold
        ws2.cell(row=r_to, column=col_i).fill = verde_claro
        ws2.cell(row=r_to, column=col_i).border = borda

    for col_letra, largura in [("A", 28), ("B", 55), ("C", 24)]:
        ws2.column_dimensions[col_letra].width = largura

    buffer = io.BytesIO()
    wb.save(buffer)
    return buffer.getvalue()


# ---------------------------------------------------------
# GERADOR DA CARTILHA + RELATÓRIO EM PDF (FPDF2)
# ---------------------------------------------------------
def gerar_pdf_cartilha(dados: dict, vpl: float, tir: float | None, score_reg: float, taxa_ocup_calc: float, taxa_ocup_max: float, checklist_itens: list[dict]) -> bytes:
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Cabeçalho
    pdf.set_fill_color(31, 78, 120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 15)
    pdf.multi_cell(
        0,
        9,
        limpar_latin1("CARTILHA PRATICA DE ANALISE DE VIABILIDADE\nE REGULARIZACAO IMOBILIARIA"),
        align="C",
        fill=True,
    )
    pdf.ln(3)
    pdf.set_text_color(80, 80, 80)
    pdf.set_font("Helvetica", "I", 9.5)
    pdf.cell(
        0,
        6,
        limpar_latin1("Projeto de Inovacao - Gestao em Negocios Imobiliarios | Paulo Kenato Gomes Francisco Carvalho (Mat. 01870493)"),
        align="C",
        new_x="LMARGIN",
        new_y="NEXT",
    )
    pdf.ln(4)

    # Seção 1: Conceitos Básicos da Cartilha
    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, limpar_latin1("1. Guia Rapido: O que avaliar antes de comprar um imovel"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 10)
    conceitos = [
        "- VPL (Valor Presente Liquido): indica quanto o investimento gera de riqueza hoje, descontada a taxa minima desejada (TMA). Se VPL > 0, o negocio e financeiramente viavel.",
        "- TIR (Taxa Interna de Retorno): mostra a rentabilidade anual real do imovel. Deve ser maior que a TMA (ex.: rendimento da renda fixa / Selic).",
        "- Payback (Simples e Descontado): revela em quantos anos o investidor recupera o capital total aplicado (compra + cartorio + reforma).",
        "- Plano Diretor e Regularizacao: garante seguranca juridica (matricula atualizada no Registro de Imoveis), respeito ao zoneamento, taxa de ocupacao e cumprimento da funcao social da propriedade.",
    ]
    for c in conceitos:
        pdf.multi_cell(0, 6, limpar_latin1(c))
        pdf.ln(1)

    # Seção 2: Resumo da Simulação Atual
    pdf.ln(2)
    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, limpar_latin1("2. Resumo da Simulacao Economico-Financeira"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 10)
    tir_txt = f"{tir * 100:.2f}% a.a." if tir is not None else "Nao aplicavel"
    resumo_linhas = [
        f"Imovel analisado: {dados['nome_imovel']}",
        f"Investimento Total Inicial (Compra + ITBI/Cartorio + Reforma): {fmt_brl(dados['inv_inicial'])}",
        f"Aluguel Liquido Mensal: {fmt_brl(dados['aluguel_mensal'] - dados['custos_mensais'])} | Prazo: {dados['prazo_anos']} anos | TMA: {dados['tma']:.1f}% a.a.",
        f"Valor de Revenda Estimado: {fmt_brl(dados['valor_revenda'])}",
        f"VPL: {fmt_brl(vpl)} | TIR: {tir_txt}",
        f"Payback Simples: {dados['pb_simples_txt']} | Payback Descontado: {dados['pb_desc_txt']}",
    ]
    for linha in resumo_linhas:
        pdf.multi_cell(0, 6, limpar_latin1(linha))

    # Seção 3: Checklist Urbanístico e Documental
    pdf.ln(3)
    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, limpar_latin1("3. Diagnostico Urbanistico e Regularizacao (Plano Diretor)"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(
        0,
        6,
        limpar_latin1(
            f"Indice de Conformidade Documental/Urbanistica: {score_reg:.0f}% | "
            f"Taxa de Ocupacao: {taxa_ocup_calc:.1f}% (Limite municipal: {taxa_ocup_max:.1f}%)"
        ),
    )
    pdf.ln(2)
    for item in checklist_itens:
        marcador = "[OK]" if item["ok"] else "[PENDENTE]"
        pdf.multi_cell(0, 5.5, limpar_latin1(f"{marcador} ({item['categoria']}) {item['item']}"))

    # Parecer Final
    pdf.ln(4)
    pdf.set_fill_color(230, 240, 230) if (vpl > 0 and score_reg >= 80 and taxa_ocup_calc <= taxa_ocup_max) else pdf.set_fill_color(255, 240, 225)
    pdf.set_font("Helvetica", "B", 11)
    if vpl > 0 and score_reg >= 80 and taxa_ocup_calc <= taxa_ocup_max:
        parecer = "PARECER INTEGRADO: INVESTIMENTO VIAVEL E EM CONFORMIDADE BASICA."
    elif vpl > 0:
        parecer = "PARECER INTEGRADO: FINANCEIRAMENTE VIAVEL, MAS COM PENDENCIAS URBANISTICAS/DOCUMENTAIS."
    else:
        parecer = "PARECER INTEGRADO: ATENCAO - RETORNO FINANCEIRO ABAIXO DA TMA (REAVALIAR PRECO OU CUSTOS)."
    pdf.multi_cell(0, 8, limpar_latin1(parecer), align="C", fill=True)

    return bytes(pdf.output())


# ---------------------------------------------------------
# CABEÇALHO DO APP
# ---------------------------------------------------------
st.title("🏠 Análise de Viabilidade Econômico-Financeira e Regularização Imobiliária")
st.caption(
    "Ferramenta Prática para Pequenos Investidores Locais | "
    "Curso: Gestão em Negócios Imobiliários — Paulo Kenato Gomes Francisco Carvalho (Matrícula: 01870493)"
)

# ---------------------------------------------------------
# BARRA LATERAL: DADOS BÁSICOS DO IMÓVEL
# ---------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Parâmetros do Imóvel")
    nome_imovel = st.text_input("Identificação do imóvel", value="Casa Residencial Padrão - Bairro Novo")
    valor_compra = st.number_input("Valor de compra (R$)", min_value=10000.0, value=220000.0, step=5000.0)
    perc_cartorio = st.number_input("ITBI + Escritura + Registro (%)", min_value=0.0, max_value=15.0, value=4.0, step=0.5)
    custo_reforma = st.number_input("Reforma / Regularização (R$)", min_value=0.0, value=15000.0, step=1000.0)

    st.divider()
    st.subheader("📈 Retorno e Premissas")
    aluguel_mensal = st.number_input("Aluguel mensal estimado (R$)", min_value=0.0, value=1800.0, step=100.0)
    custos_mensais = st.number_input("Custos mensais (IPTU / manutenção) (R$)", min_value=0.0, value=150.0, step=50.0)
    prazo_anos = st.slider("Horizonte de análise (anos)", min_value=1, max_value=15, value=5)
    valor_pos_reforma = st.number_input("Valor de mercado pós-reforma (R$)", min_value=10000.0, value=260000.0, step=5000.0)
    valorizacao_anual = st.slider("Valorização anual estimada (% a.a.)", min_value=0.0, max_value=15.0, value=6.0, step=0.5)
    tma = st.slider("TMA - Taxa Mínima de Atratividade (% a.a.)", min_value=1.0, max_value=25.0, value=10.0, step=0.5)

# Cálculos Financeiros Principais
custo_cartorio = valor_compra * (perc_cartorio / 100)
inv_inicial = valor_compra + custo_cartorio + custo_reforma
aluguel_liq_anual = (aluguel_mensal - custos_mensais) * 12
valor_revenda = valor_pos_reforma * ((1 + valorizacao_anual / 100) ** prazo_anos)

fluxos = [-inv_inicial]
for ano in range(1, prazo_anos + 1):
    fc_ano = aluguel_liq_anual + (valor_revenda if ano == prazo_anos else 0.0)
    fluxos.append(fc_ano)

vpl = calcular_vpl(tma / 100, fluxos)
tir = calcular_tir(fluxos)
pb_simples = calcular_payback(fluxos, 0.0)
pb_desc = calcular_payback(fluxos, tma / 100)

pb_simples_txt = f"{pb_simples:.2f} anos" if pb_simples is not None else f"> {prazo_anos} anos"
pb_desc_txt = f"{pb_desc:.2f} anos" if pb_desc is not None else f"> {prazo_anos} anos"

dados_simulacao = {
    "nome_imovel": nome_imovel,
    "valor_compra": valor_compra,
    "perc_cartorio": perc_cartorio,
    "custo_reforma": custo_reforma,
    "inv_inicial": inv_inicial,
    "aluguel_mensal": aluguel_mensal,
    "custos_mensais": custos_mensais,
    "prazo_anos": prazo_anos,
    "valor_revenda": valor_revenda,
    "tma": tma,
    "pb_simples_txt": pb_simples_txt,
    "pb_desc_txt": pb_desc_txt,
}

# ---------------------------------------------------------
# ABAS PRINCIPAIS (FOTO 1, FOTO 2 E FOTO 3 DO RELATÓRIO AV2)
# ---------------------------------------------------------
aba1, aba2, aba3 = st.tabs([
    "📘 1. Cartilha Didática",
    "📊 2. Simulador Financeiro (VPL, TIR e Payback)",
    "🏛️ 3. Checklist Plano Diretor e Regularização",
])

# ==================== ABA 1: CARTILHA ====================
with aba1:
    st.subheader("Guia Prático para Decisões Seguras no Mercado Imobiliário Local")
    st.info(
        "Este guia simplificado cruza indicadores clássicos da Engenharia Econômica com critérios essenciais "
        "do Plano Diretor Municipal e do Registro de Imóveis, ajudando famílias e pequenos investidores a evitar prejuízos."
    )

    col_c1, col_c2 = st.columns(2)
    with col_c1:
        st.markdown("### 💰 Pilar 1: Viabilidade Econômico-Financeira")
        st.markdown(
            """
            * **Custos Ocultos na Compra:** nunca considere apenas o preço anunciado. Some **ITBI, escritura, registro em cartório e reformas**.
            * **VPL (Valor Presente Líquido):** traz todos os ganhos futuros para o valor de hoje descontados pela sua taxa mínima desejada (**TMA**).
              * **VPL > R$ 0:** investimento viável (gera ganho real acima da TMA).
              * **VPL < R$ 0:** investimento inviável (melhor deixar o capital aplicado ou renegociar o preço).
            * **TIR (Taxa Interna de Retorno):** mostra a rentabilidade percentual anual do negócio. Só compensa se **TIR > TMA**.
            * **Payback (Simples e Descontado):** indica em quanto tempo o capital investido retorna ao seu bolso.
            """
        )

    with col_c2:
        st.markdown("### 🏛️ Pilar 2: Segurança Jurídica e Plano Diretor")
        st.markdown(
            """
            * **Matrícula Atualizada no Cartório de Registro de Imóveis:** *“quem não registra não é dono”*. Evite contratos de gaveta sem lastro registral.
            * **Zoneamento Municipal:** confirme na prefeitura se o bairro permite o uso desejado (residencial, comercial ou misto).
            * **Taxa de Ocupação (TO):** percentual máximo do terreno que pode ser coberto pela projeção da edificação no térreo. Construções fora do limite dificultam o **Habite-se** e o financiamento bancário.
            * **Função Social da Propriedade:** imóvel regular, seguro e adequado ao ordenamento urbano valoriza o patrimônio e protege o comprador.
            """
        )

# ==================== ABA 2: SIMULADOR ====================
with aba2:
    st.subheader(f"Análise Econômico-Financeira — {nome_imovel}")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Investimento Total Inicial", fmt_brl(inv_inicial), f"Cartório: {fmt_brl(custo_cartorio)}")
    m2.metric("VPL (Valor Presente Líquido)", fmt_brl(vpl), "Viável" if vpl > 0 else "Inviável")
    m3.metric("TIR (Retorno Anual)", f"{tir * 100:.2f}% a.a." if tir is not None else "N/A", f"TMA: {tma:.1f}% a.a.")
    m4.metric("Payback Descontado", pb_desc_txt, f"Simples: {pb_simples_txt}")
