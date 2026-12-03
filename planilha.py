import io
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side


def gerar_excel(d, fluxos, chk, to_calc, to_max):
    wb = openpyxl.Workbook()
    f_t = Font(name="Arial", size=12, bold=True, color="FFFFFF")
    f_s = Font(name="Arial", size=11, bold=True, color="1F4E78")
    f_b, f_n = Font(name="Arial", size=10, bold=True), Font(name="Arial", size=10)
    fh = PatternFill("solid", fgColor="1F4E78")
    fs = PatternFill("solid", fgColor="D9E1F2")
    fg = PatternFill("solid", fgColor="E2EFDA")
    bd = Border(*[Side(style="thin", color="BFBFBF")] * 4)

    ws1 = wb.active
    ws1.title = "Viabilidade Financeira"
    ws1.merge_cells("A1:D1")
    ws1["A1"] = "MODELO PRATICO DE VIABILIDADE IMOBILIARIA"
    ws1["A1"].font, ws1["A1"].fill = f_t, fh
    ws1["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 26

    ws1["A3"], ws1["A3"].font = "PREMISSAS", f_s
    prems = [
        ("Valor de Compra (R$)", d["valor_compra"], "#,##0.00"),
        ("ITBI e Cartorio (%)", d["perc_cartorio"] / 100, "0.00%"),
        ("Reforma / Regularizacao (R$)", d["custo_reforma"], "#,##0.00"),
        ("Aluguel Mensal (R$)", d["aluguel_mensal"], "#,##0.00"),
        ("Custos Mensais (R$)", d["custos_mensais"], "#,##0.00"),
        ("Prazo (anos)", d["prazo_anos"], "0"),
        ("Revenda Estimada (R$)", d["valor_revenda"], "#,##0.00"),
        ("TMA (% a.a.)", d["tma"] / 100, "0.00%"),
    ]
    for i, (lbl, val, fmt) in enumerate(prems, 4):
        ws1[f"A{i}"], ws1[f"A{i}"].font, ws1[f"A{i}"].border = lbl, f_n, bd
        ws1[f"B{i}"], ws1[f"B{i}"].font, ws1[f"B{i}"].number_format, ws1[f"B{i}"].border = val, f_b, fmt, bd

    ws1["A13"], ws1["A13"].font = "FLUXO DE CAIXA", f_s
    for col, h in enumerate(["Ano", "Descricao", "Fluxo (R$)", "Acumulado (R$)"], 1):
        c = ws1.cell(14, col, h)
        c.font, c.fill, c.border, c.alignment = f_b, fs, bd, Alignment(horizontal="center")

    ini = 15
    for t, fc in enumerate(fluxos):
        r = ini + t
        desc = "Investimento Inicial" if t == 0 else ("Aluguel + Revenda" if t == len(fluxos) - 1 else "Aluguel Liquido")
        ws1.cell(r, 1, t).alignment = Alignment(horizontal="center")
        ws1.cell(r, 2, desc)
        ws1.cell(r, 3, round(fc, 2)).number_format = "#,##0.00"
        ws1.cell(r, 4, f"=C{r}" if t == 0 else f"=D{r-1}+C{r}").number_format = "#,##0.00"
        for col in range(1, 5):
            ws1.cell(r, col).font, ws1.cell(r, col).border = f_n, bd

    fim = ini + len(fluxos) - 1
    ri = fim + 2
    ws1[f"A{ri}"], ws1[f"A{ri}"].font = "INDICADORES (FORMULAS)", f_s
    inds = [
        ("Investimento Inicial (R$)", f"=-C{ini}", "#,##0.00"),
        ("VPL (R$)", f"=NPV(B11,C{ini+1}:C{fim})+C{ini}", "#,##0.00"),
        ("TIR (% a.a.)", f"=IRR(C{ini}:C{fim})", "0.00%"),
        ("Payback Simples", d["pb_simples_txt"], "@"),
        ("Payback Descontado", d["pb_desc_txt"], "@"),
        ("Parecer", f'=IF(B{ri+2}>0,"VIAVEL","INVIAVEL")', "@"),
    ]
    for off, (lbl, form, fmt) in enumerate(inds, 1):
        for col, val in [(1, lbl), (2, form)]:
            c = ws1.cell(ri + off, col, val)
            c.font, c.fill, c.border = f_b, fg, bd
            if col == 2:
                c.number_format = fmt
    for col, w in [("A", 34), ("B", 30), ("C", 18), ("D", 18)]:
        ws1.column_dimensions[col].width = w

    ws2 = wb.create_sheet("Checklist Regularizacao")
    ws2.merge_cells("A1:C1")
    ws2["A1"] = "CHECKLIST DE REGULARIZACAO E PLANO DIRETOR"
    ws2["A1"].font, ws2["A1"].fill = f_t, fh
    ws2["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 26
    for col, h in enumerate(["Categoria", "Item", "Situacao"], 1):
        c = ws2.cell(3, col, h)
        c.font, c.fill, c.border = f_b, fs, bd
    for idx, it in enumerate(chk, 4):
        ws2.cell(idx, 1, it["categoria"]).border = bd
        ws2.cell(idx, 2, it["item"]).border = bd
        c = ws2.cell(idx, 3, "OK" if it["ok"] else "PENDENTE")
        c.font, c.border = f_b, bd
    rto = len(chk) + 5
    for col, v in enumerate(["Taxa de Ocupacao", f"{to_calc:.1f}% (Limite: {to_max:.1f}%)", "CONFORME" if to_calc <= to_max else "ACIMA"], 1):
        c = ws2.cell(rto, col, v)
        c.font, c.fill, c.border = f_b, fg, bd
    for col, w in [("A", 22), ("B", 50), ("C", 18)]:
        ws2.column_dimensions[col].width = w

    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()
  
