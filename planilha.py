import io
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side


def gerar_excel(d, fluxos, chk, to_calc, to_max, vpl, tir, score):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Viabilidade Financeira"

    azul = "17365D"
    azul_claro = "EAF1F8"
    verde_claro = "E5F3EE"
    cinza = "E5EAF0"

    fonte_titulo = Font(name="Arial", size=13, bold=True, color="FFFFFF")
    fonte_secao = Font(name="Arial", size=11, bold=True, color=azul)
    fonte_normal = Font(name="Arial", size=10, color="263445")
    fonte_negrito = Font(name="Arial", size=10, bold=True, color="263445")
    preenchimento_titulo = PatternFill("solid", fgColor=azul)
    preenchimento_secao = PatternFill("solid", fgColor=azul_claro)
    preenchimento_resultado = PatternFill("solid", fgColor=verde_claro)
    borda = Border(
        left=Side(style="thin", color=cinza),
        right=Side(style="thin", color=cinza),
        top=Side(style="thin", color=cinza),
        bottom=Side(style="thin", color=cinza),
    )

    ws.merge_cells("A1:D1")
    ws["A1"] = "RELATORIO DE VIABILIDADE ECONOMICO-FINANCEIRA"
    ws["A1"].font = fonte_titulo
    ws["A1"].fill = preenchimento_titulo
    ws["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    ws["A3"] = "PREMISSAS DA SIMULACAO"
    ws["A3"].font = fonte_secao
    ws["A3"].fill = preenchimento_secao

    premissas = [
        ("Imóvel", d["nome_imovel"], "@"),
        ("Valor de compra (R$)", d["valor_compra"], '#,##0.00'),
        ("ITBI e cartório (%)", d["perc_cartorio"] / 100, "0.00%"),
        ("Reforma / regularização (R$)", d["custo_reforma"], '#,##0.00'),
        ("Investimento inicial (R$)", d["inv_inicial"], '#,##0.00'),
        ("Aluguel mensal (R$)", d["aluguel_mensal"], '#,##0.00'),
        ("Custos mensais (R$)", d["custos_mensais"], '#,##0.00'),
        ("Prazo (anos)", d["prazo_anos"], "0"),
        ("Valor pós-reforma (R$)", d["valor_pos_reforma"], '#,##0.00'),
        ("Valorização anual (%)", d["valorizacao_anual"] / 100, "0.00%"),
        ("Valor de revenda projetado (R$)", d["valor_revenda"], '#,##0.00'),
        ("TMA (% a.a.)", d["tma"] / 100, "0.00%"),
    ]
    for row, (label, value, fmt) in enumerate(premissas, 4):
        ws.cell(row, 1, label)
        ws.cell(row, 2, value)
        ws.cell(row, 1).font = fonte_normal
        ws.cell(row, 2).font = fonte_negrito
        ws.cell(row, 2).number_format = fmt
        for col in (1, 2):
            ws.cell(row, col).border = borda

    secao_fluxo = 18
    ws.cell(secao_fluxo, 1, "FLUXO DE CAIXA PROJETADO")
    ws.cell(secao_fluxo, 1).font = fonte_secao
    ws.cell(secao_fluxo, 1).fill = preenchimento_secao

    cabecalhos = ["Ano", "Descrição", "Fluxo (R$)", "Fluxo descontado (R$)", "Acumulado descontado (R$)"]
    for col, titulo in enumerate(cabecalhos, 1):
        cel = ws.cell(secao_fluxo + 1, col, titulo)
        cel.font = fonte_negrito
        cel.fill = preenchimento_secao
        cel.alignment = Alignment(horizontal="center")
        cel.border = borda

    inicio = secao_fluxo + 2
    for ano, fluxo in enumerate(fluxos):
        linha = inicio + ano
        descricao = "Investimento inicial" if ano == 0 else (
            "Aluguel + revenda" if ano == len(fluxos) - 1 else "Aluguel líquido"
        )
        ws.cell(linha, 1, ano)
        ws.cell(linha, 2, descricao)
        ws.cell(linha, 3, round(fluxo, 2))
        ws.cell(linha, 4, f"=C{linha}/(1+$B$15)^A{linha}")
        ws.cell(linha, 5, f"=D{linha}" if ano == 0 else f"=E{linha-1}+D{linha}")
        for col in range(1, 6):
            ws.cell(linha, col).font = fonte_normal
            ws.cell(linha, col).border = borda
        for col in (3, 4, 5):
            ws.cell(linha, col).number_format = '#,##0.00'

    linha_ind = inicio + len(fluxos) + 2
    ws.cell(linha_ind, 1, "RESUMO DOS INDICADORES")
    ws.cell(linha_ind, 1).font = fonte_secao
    ws.cell(linha_ind, 1).fill = preenchimento_secao

    indicadores = [
        ("VPL calculado (R$)", vpl, '#,##0.00'),
        ("TIR calculada", tir if tir is not None else "Não determinada", "0.00%"),
        ("Payback simples", d["pb_simples_txt"], "@"),
        ("Payback descontado", d["pb_desc_txt"], "@"),
        ("Itens do checklist marcados (%)", score / 100, "0.0%"),
        ("Taxa de ocupação calculada (%)", to_calc / 100, "0.0%"),
        ("Limite de taxa de ocupação (%)", to_max / 100, "0.0%"),
    ]
    for row, (label, value, fmt) in enumerate(indicadores, linha_ind + 1):
        ws.cell(row, 1, label)
        ws.cell(row, 2, value)
        ws.cell(row, 1).font = fonte_normal
        ws.cell(row, 2).font = fonte_negrito
        ws.cell(row, 2).number_format = fmt
        for col in (1, 2):
            ws.cell(row, col).fill = preenchimento_resultado
            ws.cell(row, col).border = borda

    for col, largura in {"A": 36, "B": 31, "C": 19, "D": 23, "E": 27}.items():
        ws.column_dimensions[col].width = largura
    ws.freeze_panes = "A20"

    ws2 = wb.create_sheet("Checklist")
    ws2.merge_cells("A1:C1")
    ws2["A1"] = "CHECKLIST DE REGULARIZACAO E PLANEJAMENTO URBANO"
    ws2["A1"].font = fonte_titulo
    ws2["A1"].fill = preenchimento_titulo
    ws2["A1"].alignment = Alignment(horizontal="center")
    for col, titulo in enumerate(["Categoria", "Item", "Situação informada"], 1):
        cel = ws2.cell(3, col, titulo)
        cel.font = fonte_negrito
        cel.fill = preenchimento_secao
        cel.border = borda
    for linha, item in enumerate(chk, 4):
        valores = [
            item["categoria"],
            item["item"],
            "Marcado como conferido" if item["ok"] else "Não marcado",
        ]
        for col, valor in enumerate(valores, 1):
            cel = ws2.cell(linha, col, valor)
            cel.font = fonte_normal
            cel.border = borda

    rto = len(chk) + 5
    ws2.cell(rto, 1, "Taxa de ocupação calculada")
    ws2.cell(rto, 2, f"{to_calc:.1f}%")
    ws2.cell(rto, 3, f"Limite informado: {to_max:.1f}%")
    for col in range(1, 4):
        ws2.cell(rto, col).fill = preenchimento_resultado
        ws2.cell(rto, col).border = borda
        ws2.cell(rto, col).font = fonte_negrito

    ws2.column_dimensions["A"].width = 25
    ws2.column_dimensions["B"].width = 62
    ws2.column_dimensions["C"].width = 27
    ws2.freeze_panes = "A4"

    ws3 = wb.create_sheet("Leia-me")
    ws3["A1"] = "INFORMAÇÕES IMPORTANTES"
    ws3["A1"].font = fonte_secao
    ws3["A3"] = (
        "Planilha gerada por ferramenta acadêmica de apoio. Os resultados dependem das "
        "premissas informadas e não consideram automaticamente vacância, impostos, custos "
        "de venda, financiamento ou despesas extraordinárias."
    )
    ws3["A5"] = (
        "O percentual do checklist representa somente os itens marcados pelo usuário. "
        "Não certifica a regularidade jurídica, registral ou urbanística do imóvel."
    )
    ws3["A7"] = (
        "Confirme documentos e parâmetros junto aos órgãos públicos e profissionais competentes."
    )
    for row in (3, 5, 7):
        ws3.cell(row, 1).alignment = Alignment(wrap_text=True, vertical="top")
    ws3.column_dimensions["A"].width = 110
    ws3.row_dimensions[3].height = 48
    ws3.row_dimensions[5].height = 36
    ws3.row_dimensions[7].height = 30

    buffer = io.BytesIO()
    wb.save(buffer)
    return buffer.getvalue()
