from fpdf import FPDF

_ACENTOS = {
    "Matricula": "Matrícula",
    "Certidao": "Certidão",
    "Onus": "Ônus",
    "pendencias": "pendências",
    "Construcao": "Construção",
    "compativel": "compatível",
    "obrigatorios": "obrigatórios",
    "area": "área",
    "funcao": "função",
    "Ocupacao": "Ocupação",
}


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
    for k, v in _ACENTOS.items():
        txt = txt.replace(k, v)
    return txt.encode("latin-1", "replace").decode("latin-1")


def gerar_pdf(d, vpl, tir, score, to_calc, to_max, chk):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.add_page()
    largura = pdf.w - pdf.l_margin - pdf.r_margin

    def bloco(h, txt, align="L", fill=False):
        pdf.set_x(pdf.l_margin)
        if hasattr(pdf, "epw"):
            pdf.multi_cell(largura, h, _lat1(txt), align=align, fill=fill, new_x="LMARGIN", new_y="NEXT")
        else:
            pdf.multi_cell(largura, h, _lat1(txt), align=align, fill=fill)

    pdf.set_fill_color(31, 78, 120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 13)
    bloco(8, "CARTILHA DE VIABILIDADE ECONÔMICO-FINANCEIRA\nE REGULARIZAÇÃO IMOBILIÁRIA", align="C", fill=True)
    pdf.ln(2)
    pdf.set_text_color(90, 90, 90)
    pdf.set_font("Helvetica", "I", 9)
    bloco(6, "Gestão em Negócios Imobiliários | Paulo Kenato G. F. Carvalho (Mat. 01870493)", align="C")
    bloco(5, "Aplicação interativa: https://projetoinovadores.streamlit.app/", align="C")
    pdf.ln(3)

    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 11)
    bloco(7, "1. Guia Rápido: Indicadores e Plano Diretor")
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 9.5)
    for t in [
        "- VPL > 0: retorno supera a Taxa Mínima de Atratividade (TMA).",
        "- TIR > TMA: rentabilidade anual compensa o investimento.",
        "- Payback: anos para recuperar o capital inicial (compra + cartório + reforma).",
        "- Plano Diretor: matrícula atualizada, zoneamento e taxa de ocupação regular.",
    ]:
        bloco(5.5, t)

    pdf.ln(2)
    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 11)
    bloco(7, "2. Resumo da Simulação Financeira")
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 9.5)
    tir_t = f"{tir * 100:.2f}% a.a." if tir is not None else "N/A"
    for l in [
        f"Imóvel: {d['nome_imovel']} | Investimento Inicial: {fmt_brl(d['inv_inicial'])}",
        f"Aluguel Líquido: {fmt_brl(d['aluguel_mensal'] - d['custos_mensais'])}/mês | Prazo: {d['prazo_anos']} anos | TMA: {d['tma']:.1f}%",
        f"Revenda Estimada: {fmt_brl(d['valor_revenda'])} | VPL: {fmt_brl(vpl)} | TIR: {tir_t}",
        f"Payback Simples: {d['pb_simples_txt']} | Payback Descontado: {d['pb_desc_txt']}",
    ]:
        bloco(5.5, l)

    pdf.ln(2)
    pdf.set_text_color(31, 78, 120)
    pdf.set_font("Helvetica", "B", 11)
    bloco(7, "3. Checklist de Regularização e Plano Diretor")
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Helvetica", "", 9.5)
    bloco(5.5, f"Conformidade: {score:.0f}% | Taxa de Ocupação: {to_calc:.1f}% (Limite: {to_max:.1f}%)")
    for it in chk:
        bloco(5, f"{'[OK]' if it['ok'] else '[PENDENTE]'} ({it['categoria']}) {it['item']}")

    pdf.ln(3)
    ok = vpl > 0 and score >= 80 and to_calc <= to_max
    pdf.set_fill_color(225, 240, 225) if ok else pdf.set_fill_color(255, 238, 220)
    pdf.set_font("Helvetica", "B", 10.5)
    msg = (
        "PARECER: INVESTIMENTO VIÁVEL E REGULAR."
        if ok else ("PARECER: VIÁVEL, MAS COM PENDÊNCIAS DOCUMENTAIS." if vpl > 0 else "PARECER: RETORNO ABAIXO DA TMA - REAVALIAR.")
    )
    bloco(8, msg, align="C", fill=True)
    out = pdf.output() if hasattr(pdf, "epw") else pdf.output(dest="S")
    return out.encode("latin-1") if isinstance(out, str) else bytes(out)
    
