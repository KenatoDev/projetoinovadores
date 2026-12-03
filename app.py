import pandas as pd
import streamlit as st
from motor import calcular_vpl, calcular_tir, calcular_payback, fmt_brl, gerar_pdf
from planilha import gerar_excel

st.set_page_config(page_title="Viabilidade & Regularizacao", page_icon="🏠", layout="wide")
st.title("🏠 Análise de Viabilidade Econômico-Financeira e Regularização Imobiliária")
st.caption("Gestão em Negócios Imobiliários — Paulo Kenato Gomes Francisco Carvalho (Matrícula: 01870493)")

with st.sidebar:
    st.header("⚙️ Parâmetros do Imóvel")
    nome_imovel = st.text_input("Identificação do imóvel", "Casa Residencial Padrão - Bairro Novo")
    valor_compra = st.number_input("Valor de compra (R$)", 10000.0, value=220000.0, step=5000.0)
    perc_cartorio = st.number_input("ITBI + Escritura + Registro (%)", 0.0, 15.0, 4.0, 0.5)
    custo_reforma = st.number_input("Reforma / Regularização (R$)", 0.0, value=15000.0, step=1000.0)
    st.divider()
    st.subheader("📈 Retorno e Premissas")
    aluguel_mensal = st.number_input("Aluguel mensal estimado (R$)", 0.0, value=1800.0, step=100.0)
    custos_mensais = st.number_input("Custos mensais (IPTU/manutenção) (R$)", 0.0, value=150.0, step=50.0)
    prazo_anos = st.slider("Horizonte de análise (anos)", 1, 15, 5)
    valor_pos_reforma = st.number_input("Valor pós-reforma (R$)", 10000.0, value=260000.0, step=5000.0)
    valorizacao_anual = st.slider("Valorização anual (% a.a.)", 0.0, 15.0, 6.0, 0.5)
    tma = st.slider("TMA - Taxa Mínima de Atratividade (% a.a.)", 1.0, 25.0, 10.0, 0.5)

custo_cartorio = valor_compra * (perc_cartorio / 100)
inv_inicial = valor_compra + custo_cartorio + custo_reforma
aluguel_liq_anual = (aluguel_mensal - custos_mensais) * 12
valor_revenda = valor_pos_reforma * ((1 + valorizacao_anual / 100) ** prazo_anos)
fluxos = [-inv_inicial] + [aluguel_liq_anual + (valor_revenda if a == prazo_anos else 0.0) for a in range(1, prazo_anos + 1)]

vpl = calcular_vpl(tma / 100, fluxos)
tir = calcular_tir(fluxos)
pb_s = calcular_payback(fluxos, 0.0)
pb_d = calcular_payback(fluxos, tma / 100)
pb_s_txt = f"{pb_s:.2f} anos" if pb_s is not None else f"> {prazo_anos} anos"
pb_d_txt = f"{pb_d:.2f} anos" if pb_d is not None else f"> {prazo_anos} anos"

dados = dict(
    nome_imovel=nome_imovel, valor_compra=valor_compra, perc_cartorio=perc_cartorio,
    custo_reforma=custo_reforma, inv_inicial=inv_inicial, aluguel_mensal=aluguel_mensal,
    custos_mensais=custos_mensais, prazo_anos=prazo_anos, valor_revenda=valor_revenda,
    tma=tma, pb_simples_txt=pb_s_txt, pb_desc_txt=pb_d_txt,
)

aba1, aba2, aba3 = st.tabs(["📘 1. Cartilha Didática", "📊 2. Simulador Financeiro", "🏛️ 3. Checklist Plano Diretor"])

with aba1:
    st.subheader("Guia Prático para Decisões Seguras no Mercado Imobiliário Local")
    st.info("Cruza indicadores de Engenharia Econômica (VPL, TIR e Payback) com diretrizes do Plano Diretor e Registro de Imóveis.")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            "### 💰 Pilar 1: Viabilidade Financeira\n"
            "* **Custos Ocultos:** some ITBI, escritura, registro e reformas.\n"
            "* **VPL > 0:** negócio gera riqueza acima da TMA.\n"
            "* **TIR > TMA:** rentabilidade anual supera a taxa mínima.\n"
            "* **Payback:** tempo de retorno do capital investido."
        )
    with c2:
        st.markdown(
            "### 🏛️ Pilar 2: Regularização e Plano Diretor\n"
            "* **Matrícula Atualizada:** evite contratos de gaveta.\n"
            "* **Zoneamento:** confirme o uso permitido na prefeitura.\n"
            "* **Taxa de Ocupação:** respeite o limite do terreno para obter Habite-se.\n"
            "* **Função Social:** imóvel regular protege e valoriza o patrimônio."
        )

with aba2:
    st.subheader(f"Análise Econômico-Financeira — {nome_imovel}")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Investimento Inicial", fmt_brl(inv_inicial), f"Cartório: {fmt_brl(custo_cartorio)}")
    m2.metric("VPL", fmt_brl(vpl), "Viável" if vpl > 0 else "Inviável")
    m3.metric("TIR", f"{tir * 100:.2f}% a.a." if tir else "N/A", f"TMA: {tma:.1f}% a.a.")
    m4.metric("Payback Descontado", pb_d_txt, f"Simples: {pb_s_txt}")
    if vpl > 0 and tir and tir * 100 > tma:
        st.success("✅ **VIÁVEL:** Retorno acima da TMA (VPL positivo e TIR superior à taxa mínima).")
    else:
        st.error("⚠️ **INVIÁVEL:** Retorno abaixo da TMA. Renegocie preço ou revise custos.")
    df = pd.DataFrame({
        "Ano": list(range(prazo_anos + 1)),
        "Fluxo de Caixa (R$)": [round(f, 2) for f in fluxos],
        "Fluxo Descontado (R$)": [round(f / ((1 + tma / 100) ** t), 2) for t, f in enumerate(fluxos)],
    })
    df["Acumulado Descontado (R$)"] = df["Fluxo Descontado (R$)"].cumsum().round(2)
    g1, g2 = st.columns([1.2, 1])
    g1.dataframe(df, use_container_width=True, hide_index=True)
    g2.bar_chart(df.set_index("Ano")[["Fluxo Descontado (R$)", "Acumulado Descontado (R$)"]])

with aba3:
    st.subheader("Checklist de Regularização Documental e Plano Diretor")
    u1, u2 = st.columns(2)
    with u1:
        c_mat = st.checkbox("Matrícula atualizada no Registro de Imóveis (< 30 dias)", True)
        c_onu = st.checkbox("Certidão Negativa de Ônus Reais e Ações sem pendências", True)
        c_ipt = st.checkbox("Certidão Negativa de Débitos de IPTU em dia", True)
        c_hab = st.checkbox("Construção averbada na matrícula (Habite-se / CND)", True)
    with u2:
        c_zon = st.checkbox("Zoneamento compatível com o uso pretendido", True)
        c_rec = st.checkbox("Recuos obrigatórios respeitam o Código de Obras", True)
        c_fun = st.checkbox("Livre de área de risco/APP e cumpre função social", True)
        a1, a2, a3 = st.columns(3)
        terreno = a1.number_input("Terreno (m²)", 50.0, value=200.0, step=10.0)
        projecao = a2.number_input("Área térreo (m²)", 10.0, value=110.0, step=5.0)
        to_max = a3.number_input("Limite TO (%)", 10.0, 100.0, 70.0, 5.0)
        to_calc = (projecao / terreno) * 100
        c_to = to_calc <= to_max
        (st.success if c_to else st.error)(f"Taxa de Ocupação: **{to_calc:.1f}%** (Limite: {to_max:.1f}%)")

    chk = [
        {"categoria": "Documental", "item": "Matricula atualizada (< 30 dias)", "ok": c_mat},
        {"categoria": "Documental", "item": "Certidao de Onus Reais sem pendencias", "ok": c_onu},
        {"categoria": "Documental", "item": "Certidao Negativa de IPTU", "ok": c_ipt},
        {"categoria": "Documental", "item": "Construcao averbada / Habite-se", "ok": c_hab},
        {"categoria": "Plano Diretor", "item": "Zoneamento compativel", "ok": c_zon},
        {"categoria": "Plano Diretor", "item": "Recuos obrigatorios atendidos", "ok": c_rec},
        {"categoria": "Plano Diretor", "item": "Livre de area de risco e cumpre funcao social", "ok": c_fun},
        {"categoria": "Plano Diretor", "item": f"Taxa de Ocupacao ({to_calc:.1f}% <= {to_max:.1f}%)", "ok": c_to},
    ]
    score = (sum(i["ok"] for i in chk) / len(chk)) * 100
    st.divider()
    r1, r2 = st.columns([1, 2])
    r1.metric("Segurança Jurídica e Urbanística", f"{score:.0f}%", f"{sum(i['ok'] for i in chk)}/{len(chk)} OK")
    if vpl > 0 and score == 100:
        r2.success("🏆 **PARECER INTEGRADO:** Imóvel financeiramente viável e 100% regular.")
    elif vpl > 0:
        r2.warning("⚠️ **PARECER INTEGRADO:** Viável financeiramente, mas regularize pendências.")
    else:
        r2.error("🚨 **PARECER INTEGRADO:** Alto risco financeiro e/ou documental.")

st.divider()
dl1, dl2 = st.columns(2)
dl1.download_button("📄 Baixar Cartilha e Diagnóstico (PDF)", gerar_pdf(dados, vpl, tir, score, to_calc, to_max, chk), "Cartilha_Viabilidade.pdf", "application/pdf", use_container_width=True)
dl2.download_button("📊 Baixar Planilha com Fórmulas (.xlsx)", gerar_excel(dados, fluxos, chk, to_calc, to_max), "Planilha_Viabilidade.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    
