
import io
import openpyxl

from openpyxl.styles import (
    Font,
    PatternFill,
    Alignment,
    Border,
    Side,
)
from openpyxl.utils import get_column_letter


def gerar_excel(d, fluxos, chk, to_calc, to_max, vpl, tir, score):
    """Gera a planilha de análise preliminar de viabilidade imobiliária."""

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Viabilidade Financeira"

    # -----------------------------------------------------
    # IDENTIDADE VISUAL
    # -----------------------------------------------------

    azul = "17365D"
    azul_claro = "EAF1F8"
    verde_claro = "E5F3EE"
    cinza = "E5EAF0"
    branco = "FFFFFF"
    texto = "263445"

    fonte_titulo = Font(
        name="Arial", size=13, bold=True, color=branco
    )
    fonte_secao = Font(
        name="Arial", size=11, bold=True, color=azul
    )
    fonte_normal = Font(
        name="Arial", size=10, color=texto
    )
    fonte_negrito = Font(
        name="Arial", size=10, bold=True, color=texto
    )
    fonte_observacao = Font(
        name="Arial", size=9, italic=True, color="5A6978"
    )

    preenchimento_titulo = PatternFill(
        "solid", fgColor=azul
    )
    preenchimento_secao = PatternFill(
        "solid", fgColor=azul_claro
    )
    preenchimento_resultado = PatternFill(
        "solid", fgColor=verde_claro
    )

    borda = Border(
        left=Side(style="thin", color=cinza),
        right=Side(style="thin", color=cinza),
        top=Side(style="thin", color=cinza),
        bottom=Side(style="thin", color=cinza),
    )

    formato_moeda = '"R$" #,##0.00'
    formato_percentual = "0.00%"
    formato_numero = "#,##0.00"

    def formatar_secao(planilha, celula, titulo):
        planilha[celula] = titulo
        planilha[celula].font = fonte_secao
        planilha[celula].fill = preenchimento_secao
        planilha[celula].alignment = Alignment(
            vertical="center"
        )

    def formatar_cabecalho(planilha, linha, titulos):
        for coluna, titulo in enumerate(titulos, 1):
            celula = planilha.cell(linha, coluna, titulo)
            celula.font = fonte_negrito
            celula.fill = preenchimento_secao
            celula.alignment = Alignment(
                horizontal="center",
                vertical="center",
                wrap_text=True,
            )
            celula.border = borda

    def formatar_linha(planilha, linha, quantidade_colunas):
        for coluna in range(1, quantidade_colunas + 1):
            celula = planilha.cell(linha, coluna)
            celula.font = fonte_normal
            celula.border = borda
            celula.alignment = Alignment(
                vertical="center",
                wrap_text=True,
            )

    # -----------------------------------------------------
    # ABA 1 - VIABILIDADE FINANCEIRA
    # -----------------------------------------------------

    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:E1")
    ws["A1"] = "RELATÓRIO DE ANÁLISE IMOBILIÁRIA"
    ws["A1"].font = fonte_titulo
    ws["A1"].fill = preenchimento_titulo
    ws["A1"].alignment = Alignment(
        horizontal="center",
        vertical="center",
    )
    ws.row_dimensions[1].height = 30

    ws.merge_cells("A2:E2")
    ws["A2"] = "Inteligência para Decisões Imobiliárias"
    ws["A2"].font = Font(
        name="Arial", size=11, bold=True, color=azul
    )
    ws["A2"].alignment = Alignment(horizontal="center")

    ws.merge_cells("A3:E3")
    ws["A3"] = (
        "Gestão em Negócios Imobiliários | Projeto acadêmico"
    )
    ws["A3"].font = fonte_observacao
    ws["A3"].alignment = Alignment(horizontal="center")

    ws.merge_cells("A4:E4")
    ws["A4"] = (
        "Desenvolvedor: Paulo Kenato Gomes Francisco Carvalho "
        "| Matrícula: 01870493"
    )
    ws["A4"].font = fonte_observacao
    ws["A4"].alignment = Alignment(horizontal="center")

    # Premissas
    formatar_secao(ws, "A6", "1. PREMISSAS DA SIMULAÇÃO")

    premissas = [
        ("Imóvel", d["nome_imovel"], "@"),
        ("Valor de compra (R$)", d["valor_compra"], formato_moeda),
        (
            "ITBI, escritura e registro (%)",
            d["perc_cartorio"] / 100,
            formato_percentual,
        ),
        (
            "Reforma / regularização (R$)",
            d["custo_reforma"],
            formato_moeda,
        ),
        (
            "Investimento inicial (R$)",
            d["inv_inicial"],
            formato_moeda,
        ),
        (
            "Aluguel mensal estimado (R$)",
            d["aluguel_mensal"],
            formato_moeda,
        ),
        (
            "Custos mensais estimados (R$)",
            d["custos_mensais"],
            formato_moeda,
        ),
        ("Prazo da simulação (anos)", d["prazo_anos"], "0"),
        (
            "Valor pós-reforma (R$)",
            d["valor_pos_reforma"],
            formato_moeda,
        ),
        (
            "Valorização anual (%)",
            d["valorizacao_anual"] / 100,
            formato_percentual,
        ),
        (
            "Valor de revenda projetado (R$)",
            d["valor_revenda"],
            formato_moeda,
        ),
        (
            "TMA (% a.a.)",
            d["tma"] / 100,
            formato_percentual,
        ),
    ]

    for linha, (rotulo, valor, formato) in enumerate(premissas, 7):
        ws.cell(linha, 1, rotulo)
        ws.cell(linha, 2, valor)

        ws.cell(linha, 1).font = fonte_normal
        ws.cell(linha, 2).font = fonte_negrito
        ws.cell(linha, 2).number_format = formato

        for coluna in (1, 2):
            ws.cell(linha, coluna).border = borda
            ws.cell(linha, coluna).alignment = Alignment(
                vertical="center",
                wrap_text=True,
            )

    # A TMA permanece na célula B18 neste novo layout.
    linha_tma = 18

    # -----------------------------------------------------
    # FLUXO DE CAIXA
    # -----------------------------------------------------

    linha_secao_fluxo = 21
    formatar_secao(
        ws,
        f"A{linha_secao_fluxo}",
        "2. FLUXO DE CAIXA PROJETADO",
    )

    linha_cabecalho = linha_secao_fluxo + 1

    cabecalhos = [
        "Ano",
        "Descrição",
        "Fluxo (R$)",
        "Fluxo descontado (R$)",
        "Acumulado descontado (R$)",
    ]

    formatar_cabecalho(ws, linha_cabecalho, cabecalhos)

    inicio_fluxo = linha_cabecalho + 1

    for ano, fluxo in enumerate(fluxos):
        linha = inicio_fluxo + ano

        if ano == 0:
            descricao = "Investimento inicial"
        elif ano == len(fluxos) - 1:
            descricao = "Aluguel líquido + revenda"
        else:
            descricao = "Aluguel líquido"

        ws.cell(linha, 1, ano)
        ws.cell(linha, 2, descricao)
        ws.cell(linha, 3, round(fluxo, 2))

        # Desconto dos fluxos pela TMA informada.
        ws.cell(
            linha,
            4,
            f"=C{linha}/(1+$B${linha_tma})^A{linha}",
        )

        # Acumulação dos fluxos descontados.
        if ano == 0:
            ws.cell(linha, 5, f"=D{linha}")
        else:
            ws.cell(
                linha,
                5,
                f"=E{linha - 1}+D{linha}",
            )

        formatar_linha(ws, linha, 5)

        for coluna in (3, 4, 5):
            ws.cell(linha, coluna).number_format = formato_moeda

        ws.cell(linha, 1).alignment = Alignment(
            horizontal="center"
        )

    fim_fluxo = inicio_fluxo + len(fluxos) - 1

    # -----------------------------------------------------
    # INDICADORES FINANCEIROS
    # -----------------------------------------------------

    linha_indicadores = fim_fluxo + 3

    formatar_secao(
        ws,
        f"A{linha_indicadores}",
        "3. RESUMO DOS INDICADORES",
    )

    # O VPL informado pelo simulador é mantido para
    # preservar o resultado calculado pelo motor.py.
    # A planilha também apresenta uma conferência por fórmula.
    vpl_planilha = (
        f"=SUM(D{inicio_fluxo}:D{fim_fluxo})"
        if fluxos
        else 0
    )

    indicadores = [
        (
            "VPL calculado pelo simulador (R$)",
            vpl,
            formato_moeda,
        ),
        (
            "VPL recalculado na planilha (R$)",
            vpl_planilha,
            formato_moeda,
        ),
        (
            "TIR calculada",
            tir if tir is not None else "Não determinada",
            formato_percentual,
        ),
        (
            "Payback simples",
            d["pb_simples_txt"],
            "@",
        ),
        (
            "Payback descontado",
            d["pb_desc_txt"],
            "@",
        ),
        (
            "Itens do checklist marcados (%)",
            score / 100,
            "0.0%",
        ),
        (
            "Taxa de ocupação calculada (%)",
            to_calc / 100,
            "0.0%",
        ),
        (
            "Limite de ocupação informado (%)",
            to_max / 100,
            "0.0%",
        ),
    ]

    for linha, (rotulo, valor, formato) in enumerate(
        indicadores,
        linha_indicadores + 1,
    ):
        ws.cell(linha, 1, rotulo)
        ws.cell(linha, 2, valor)

        ws.cell(linha, 1).font = fonte_normal
        ws.cell(linha, 2).font = fonte_negrito
        ws.cell(linha, 2).number_format = formato

        for coluna in (1, 2):
            ws.cell(coluna=coluna, row=linha).fill = (
                preenchimento_resultado
            )
            ws.cell(linha, coluna).border = borda

    linha_obs = linha_indicadores + len(indicadores) + 2

    ws.merge_cells(
        start_row=linha_obs,
        start_column=1,
        end_row=linha_obs + 1,
        end_column=5,
    )

    ws.cell(
        linha_obs,
        1,
        (
            "A classificação financeira é indicativa. "
            "Os resultados dependem das premissas informadas "
            "e não representam garantia de retorno ou recomendação "
            "de compra."
        ),
    )
    ws.cell(linha_obs, 1).font = fonte_observacao
    ws.cell(linha_obs, 1).alignment = Alignment(
        wrap_text=True,
        vertical="center",
    )
    ws.row_dimensions[linha_obs].height = 28

    # Larguras e impressão
    larguras = {
        "A": 39,
        "B": 32,
        "C": 21,
        "D": 25,
        "E": 29,
    }

    for coluna, largura in larguras.items():
        ws.column_dimensions[coluna].width = largura

    ws.freeze_panes = f"A{inicio_fluxo}"
    ws.auto_filter.ref = (
        f"A{linha_cabecalho}:E{fim_fluxo}"
        if fluxos
        else f"A{linha_cabecalho}:E{linha_cabecalho}"
    )

    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.page_setup.orientation = "landscape"
    ws.print_title_rows = f"1:{linha_cabecalho}"

    # -----------------------------------------------------
    # ABA 2 - CHECKLIST
    # -----------------------------------------------------

    ws2 = wb.create_sheet("Checklist")
    ws2.sheet_view.showGridLines = False

    ws2.merge_cells("A1:C1")
    ws2["A1"] = "CHECKLIST DE REGULARIZAÇÃO E PLANEJAMENTO"
    ws2["A1"].font = fonte_titulo
    ws2["A1"].fill = preenchimento_titulo
    ws2["A1"].alignment = Alignment(
        horizontal="center",
        vertical="center",
        wrap_text=True,
    )
    ws2.row_dimensions[1].height = 30

    ws2.merge_cells("A2:C2")
    ws2["A2"] = (
        "Situação informada pelo usuário — não representa certificação."
    )
    ws2["A2"].font = fonte_observacao
    ws2["A2"].alignment = Alignment(horizontal="center")

    formatar_cabecalho(
        ws2,
        4,
        ["Categoria", "Item", "Situação informada"],
    )

    for linha, item in enumerate(chk, 5):
        valores = [
            item.get("categoria", "Geral"),
            item.get("item", "Item sem descrição"),
            (
                "Marcado pelo usuário"
                if item.get("ok", False)
                else "Não marcado"
            ),
        ]

        for coluna, valor in enumerate(valores, 1):
            celula = ws2.cell(linha, coluna, valor)
            celula.font = fonte_normal
            celula.border = borda
            celula.alignment = Alignment(
                vertical="center",
                wrap_text=True,
            )

    linha_to = len(chk) + 7

    formatar_secao(
        ws2,
        f"A{linha_to}",
        "TAXA DE OCUPAÇÃO",
    )

    ws2.cell(linha_to + 1, 1, "Taxa calculada")
    ws2.cell(linha_to + 1, 2, to_calc / 100)
    ws2.cell(linha_to + 1, 2).number_format = "0.0%"

    ws2.cell(linha_to + 2, 1, "Limite informado")
    ws2.cell(linha_to + 2, 2, to_max / 100)
    ws2.cell(linha_to + 2, 2).number_format = "0.0%"

    for linha in (linha_to + 1, linha_to + 2):
        for coluna in (1, 2):
            celula = ws2.cell(linha, coluna)
            celula.font = fonte_negrito
            celula.fill = preenchimento_resultado
            celula.border = borda

    linha_alerta = linha_to + 4

    ws2.merge_cells(
        start_row=linha_alerta,
        start_column=1,
        end_row=linha_alerta + 2,
        end_column=3,
    )

    ws2.cell(
        linha_alerta,
        1,
        (
            "IMPORTANTE: a taxa de ocupação calculada é uma "
            "estimativa matemática baseada nos dados informados. "
            "O limite utilizado precisa ser confirmado na legislação "
            "municipal aplicável, no Plano Diretor, nas normas "
            "urbanísticas ou com profissional competente. "
            "O preenchimento do checklist não comprova a regularidade "
            "do imóvel."
        ),
    )
    ws2.cell(linha_alerta, 1).font = fonte_observacao
    ws2.cell(linha_alerta, 1).alignment = Alignment(
        wrap_text=True,
        vertical="center",
    )
    ws2.row_dimensions[linha_alerta].height = 45

    ws2.column_dimensions["A"].width = 28
    ws2.column_dimensions["B"].width = 68
    ws2.column_dimensions["C"].width = 30

    ws2.freeze_panes = "A5"
    ws2.auto_filter.ref = f"A4:C{len(chk) + 4}"

    ws2.sheet_properties.pageSetUpPr.fitToPage = True
    ws2.page_setup.fitToWidth = 1
    ws2.page_setup.fitToHeight = 0
    ws2.page_setup.orientation = "landscape"

    # -----------------------------------------------------
    # ABA 3 - LEIA-ME
    # -----------------------------------------------------

    ws3 = wb.create_sheet("Leia-me")
    ws3.sheet_view.showGridLines = False

    ws3.merge_cells("A1:B1")
    ws3["A1"] = "INFORMAÇÕES IMPORTANTES"
    ws3["A1"].font = fonte_titulo
    ws3["A1"].fill = preenchimento_titulo
    ws3["A1"].alignment = Alignment(
        horizontal="center",
        vertical="center",
    )
    ws3.row_dimensions[1].height = 28

    ws3["A3"] = "PROJETO"
    ws3["A3"].font = fonte_secao

    ws3["A4"] = "Inteligência para Decisões Imobiliárias"
    ws3["A4"].font = fonte_negrito

    ws3["A5"] = (
        "Projeto acadêmico do curso de Gestão em Negócios Imobiliários."
    )
    ws3["A5"].font = fonte_normal

    ws3["A7"] = "DESENVOLVEDOR"
    ws3["A7"].font = fonte_secao

    ws3["A8"] = "Paulo Kenato Gomes Francisco Carvalho"
    ws3["A8"].font = fonte_negrito

    ws3["A9"] = "Matrícula acadêmica: 01870493"
    ws3["A9"].font = fonte_normal

    ws3["A11"] = "LIMITAÇÕES DA SIMULAÇÃO"
    ws3["A11"].font = fonte_secao

    observacoes = [
        (
            "1. Os resultados dependem dos valores e das premissas "
            "informados pelo usuário."
        ),
        (
            "2. A projeção não considera automaticamente vacância, "
            "impostos, custos de venda, financiamento, inflação "
            "ou despesas extraordinárias."
        ),
        (
            "3. As estimativas de aluguel e revenda não garantem "
            "renda, valorização ou liquidez do imóvel."
        ),
        (
            "4. O VPL recalculado na planilha utiliza os fluxos "
            "projetados e a TMA informada nas premissas."
        ),
        (
            "5. A TIR é uma estimativa calculada pelo simulador e "
            "pode não ser determinada em todos os cenários."
        ),
        (
            "6. O percentual do checklist representa apenas os "
            "itens marcados pelo usuário. Não certifica a "
            "regularidade jurídica, registral ou urbanística."
        ),
        (
            "7. A taxa de ocupação calculada não confirma que o "
            "limite informado está de acordo com a legislação."
        ),
        (
            "8. A aplicação não realiza consultas automáticas "
            "a cartórios, prefeituras ou bases oficiais."
        ),
    ]

    for linha, observacao in enumerate(observacoes, 13):
        ws3.cell(linha, 1, observacao)
        ws3.cell(linha, 1).font = fonte_normal
        ws3.cell(linha, 1).alignment = Alignment(
            wrap_text=True,
            vertical="center",
        )
        ws3.row_dimensions[linha].height = 32

    ws3["A22"] = "ORIENTAÇÃO PROFISSIONAL"
    ws3["A22"].font = fonte_secao

    ws3["A23"] = (
        "Para avaliação de mercado e intermediação, procure "
        "corretor de imóveis habilitado."
    )
    ws3["A24"] = (
        "Questões jurídicas devem ser analisadas por advogado."
    )
    ws3["A25"] = (
        "Aspectos técnicos e urbanísticos devem ser verificados "
        "com engenheiro, arquiteto e/ou órgão municipal competente."
    )

    for linha in (23, 24, 25):
        ws3.cell(linha, 1).font = fonte_normal
        ws3.cell(linha, 1).alignment = Alignment(
            wrap_text=True,
            vertical="center",
        )
        ws3.row_dimensions[linha].height = 28

    ws3["A27"] = "AVISO"
    ws3["A27"].font = fonte_secao

    ws3.merge_cells("A28:B30")
    ws3["A28"] = (
        "Esta planilha é uma ferramenta acadêmica de apoio à "
        "análise preliminar. Não substitui avaliação profissional, "
        "conferência documental, consulta à legislação vigente "
        "ou orientação jurídica. A classificação financeira "
        "não constitui recomendação de compra ou investimento."
    )
    ws3["A28"].font = fonte_observacao
    ws3["A28"].alignment = Alignment(
        wrap_text=True,
        vertical="center",
    )

    ws3.column_dimensions["A"].width = 105
    ws3.column_dimensions["B"].width = 25

    # -----------------------------------------------------
    # EXPORTAÇÃO
    # -----------------------------------------------------

    buffer = io.BytesIO()
    wb.save(buffer)

    return buffer.getvalue()
    
