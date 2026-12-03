from fpdf import FPDF


def calcular_vpl(taxa, fluxos):
    return sum(fc / ((1 + taxa) ** t) for t, fc in enumerate(fluxos))


def calcular_tir(fluxos):
    if all(f >= 0 for f in fluxos) or all(f <= 0 for f in fluxos):
        return None
    lo, hi = -0.99, 5.0
    flo, fhi = calcular_vpl(lo, fluxos), calcular_vpl(hi, fluxos)
    if flo * fhi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        fmid = calcular_vpl(mid, fluxos)
        if abs(fmid) < 1e-7:
            return mid
        if flo * fmid < 0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return (lo + hi) / 2


def calcular_payback(fluxos, taxa=0.0):
    acum = fluxos[0]
    if acum >= 0:
        return 0.0
    for t in range(1, len(fluxos)):
        fc = fluxos[t] / ((1 + taxa) ** t)
        ant = acum
        acum += fc
        if acum >= 0 and fc > 0:
            return (t - 1) + abs(ant) / fc
    return None


def fmt_brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _lat1(txt):
    return txt.encode("latin-1", "replace").decode("latin-1")


def gerar_pdf(d, vpl, tir, score, to_calc, to_max, chk):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.add_page()

    pdf.set_fill_color(31, 78, 120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 13)
    pdf.multi_cell(
        0, 8,
        _lat1("CARTILHA DE VIABILIDADE ECONOMICO-FINANCEIRA\nE REGULARIZACAO IMOBILIARIA"),
        align="C", fill=True,
    )
    pdf.ln(2)
    pdf.set_text_color(90, 90, 90)
    pdf.set_font("Helvetica", "I", 9)
    pdf.multi_cell(0, 6, _lat1("Gestao em Negocios Imobiliarios | Paulo Kenato G. F. Carvalho (Mat. 01870493)"), align="C")
    pdf.ln(3)

    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 11)
    pdf.multi_cell(0, 7, _lat1("1. Guia Rapido: Indicadores e Plano Diretor"))
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 9.5)
    for t in [
        "- VPL > 0: retorno supera a Taxa Minima de Atratividade (TMA).",
        "- TIR > TMA: rentabilidade anual compensa o investimento.",
        "- Payback: anos para recuperar o capital inicial (compra + cartorio + reforma).",
        "- Plano Diretor: matricula atualizada, zoneamento e taxa de ocupacao regular.",
    ]:
        pdf.multi_cell(0, 5.5, _lat1(t))

    pdf.ln(2)
    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 11)
    pdf.multi_cell(0, 7, _lat1("2. Resumo da Simulacao Financeira"))
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 9.5)
    tir_t = f"{tir * 100:.2f}% a.a." if tir is not None else "N/A"
    for l in [
        f"Imovel: {d['nome_imovel']} | Investimento Inicial: {fmt_brl(d['inv_inicial'])}",
        f"Aluguel Liquido: {fmt_brl(d['aluguel_mensal'] - d['custos_mensais'])}/mes | Prazo: {d['prazo_anos']} anos | TMA: {d['tma']:.1f}%",
        f"Revenda Estimada: {fmt_brl(d['valor_revenda'])} | VPL: {fmt_brl(vpl)} | TIR: {tir_t}",
        f"Payback Simples: {d['pb_simples_txt']} | Payback Descontado: {d['pb_desc_txt']}",
    ]:
        pdf.multi_cell(0, 5.5, _lat1(l))

    pdf.ln(2)
    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 11)
    pdf.multi_cell(0, 7, _lat1("3. Checklist de Regularizacao e Plano Diretor"))
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 9.5)
    pdf.multi_cell(0, 5.5, _lat1(f"Conformidade: {score:.0f}% | Taxa de Ocupacao: {to_calc:.1f}% (Limite: {to_max:.1f}%)"))
    for it in chk:
        pdf.multi_cell(0, 5, _lat1(f"{'[OK]' if it['ok'] else '[PENDENTE]'} ({it['categoria']}) {it['item']}"))

    pdf.ln(3)
    ok = vpl > 0 and score >= 80 and to_calc <= to_max
    pdf.set_fill_color(225, 240, 225) if ok else pdf.set_fill_color(255, 238, 220)
    pdf.set_font("Helvetica", "B", 10.5)
    msg = (
        "PARECER: INVESTIMENTO VIAVEL E REGULAR."
        if ok else ("PARECER: VIAVEL, MAS COM PENDENCIAS DOCUMENTAIS." if vpl > 0 else "PARECER: RETORNO ABAIXO DA TMA - REAVALIAR.")
    )
    pdf.multi_cell(0, 8, _lat1(msg), align="C", fill=True)
    out = pdf.output() if hasattr(pdf, "epw") else pdf.output(dest="S")
    return out.encode("latin-1") if isinstance(out, str) else bytes(out)
      
