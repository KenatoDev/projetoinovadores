
import pandas as pd
import streamlit as st

from motor import (
    calcular_vpl, calcular_tir, calcular_payback,
    fmt_brl, gerar_pdf, classificar_resultado
)
from planilha import gerar_excel
from conteudo import render_aba_cartilha, render_aba_troca_experiencia


# =========================================================
# CONFIGURAÇÃO
# =========================================================

st.set_page_config(
    page_title="Inteligência para Decisões Imobiliárias",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
:root {
    --navy:#17365D;
    --blue:#2864A5;
    --green:#18866B;
    --ink:#263445;
    --muted:#66758A;
    --line:#E3EAF2;
    --surface:#FFFFFF;
    --canvas:#F4F7FB;
}
.stApp {background:var(--canvas);color:var(--ink);}
.block-container {max-width:1440px;padding-top:1.5rem;padding-bottom:3rem;}
h1,h2,h3 {color:var(--navy);letter-spacing:-.4px;}
h1 {font-size:clamp(1.55rem,3vw,2.25rem)!important;font-weight:760!important;}
h2 {font-size:1.4rem!important;}
h3 {font-size:1.08rem!important;}
p,li,label {color:var(--ink);}
small,[data-testid="stCaptionContainer"] {color:var(--muted);}
[data-testid="stSidebar"] {background:#fff;border-right:1px solid var(--line);}
[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3 {color:var(--navy);}
[data-testid="stMetric"] {
    background:var(--surface);border:1px solid var(--line);
    border-radius:14px;padding:14px;min-height:108px;
    box-shadow:0 2px 8px rgba(23,54,93,.035);
}
[data-testid="stMetricLabel"] {color:var(--muted);font-weight:650;}
[data-testid="stMetricValue"] {
    color:var(--navy);font-weight:760;
    font-size:clamp(1rem,2vw,1.6rem);
}
div[data-testid="stExpander"] {
    background:#fff;border:1px solid var(--line);border-radius:12px;
}
div[data-testid="stTabs"] button[role="tab"] {
    font-weight:650;padding-top:11px;padding-bottom:11px;
}
div.stButton>button,div.stDownloadButton>button {
    border-radius:9px;font-weight:650;min-height:42px;
}
div[data-testid="stAlert"] {border-radius:11px;}
div[data-testid="stDataFrame"] {
    border:1px solid var(--line);border-radius:10px;overflow:hidden;
}
.hero {
    background:linear-gradient(110deg,#17365D,#285B8F);
    color:white;padding:22px 25px;border-radius:16px;margin-bottom:18px;
}
.hero h2 {color:white!important;margin:0 0 7px;}
.hero p {color:#E8F0F8!important;margin:0;line-height:1.5;}
.note {
    background:#EEF4FA;border-left:4px solid var(--blue);
    padding:12px 15px;border-radius:7px;margin:8px 0 16px;
}
.professional {
    background:#F0F6F4;border:1px solid #D5E8E0;
    border-radius:12px;padding:14px;margin:12px 0;
}
.professional strong {color:#17634F;}
@media(max-width:768px) {
    .block-container {padding:1rem .85rem 2rem;}
    [data-testid="stMetric"] {padding:10px;min-height:94px;}
    div[data-testid="stTabs"] button[role="tab"] {
        font-size:.75rem;padding:8px 3px;
    }
    .hero {padding:17px;}
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# APRESENTAÇÃO
# =========================================================

st.markdown("""
<div class="hero">
    <h2>🏠 Inteligência para decisões imobiliárias</h2>
    <p>Informação financeira, educação imobiliária e análise preliminar
    para apoiar decisões mais conscientes sobre imóveis.</p>
</div>
""", unsafe_allow_html=True)

st.caption("Laboratório de Projetos Inovadores · Gestão em Negócios Imobiliários")

with st.expander("Sobre o projeto", expanded=False):
    st.write(
        "Ferramenta acadêmica de apoio à análise inicial de imóveis, "
        "com simulação financeira, conteúdos educativos e checklist "
        "preliminar documental e urbanístico."
    )
    st.markdown("""
    **Desenvolvimento e análise preliminar:**  
    Paulo Kenato Gomes Francisco Carvalho  
    **Matrícula:** 01870493
    """)
    st.info(
        "Os resultados dependem das informações inseridas. A ferramenta "
        "não consulta automaticamente cartórios, prefeituras, certidões "
        "ou bases de mercado e não substitui avaliação de mercado, "
        "orientação jurídica ou análise de profissional habilitado."
    )


# =========================================================
# PARÂMETROS DO IMÓVEL
# =========================================================

with st.sidebar:
    st.markdown("## 🏡 Parâmetros do imóvel")
    st.caption("Edite os dados para atualizar a simulação.")

    with st.expander("01 · Aquisição", expanded=True):
        nome_imovel = st.text_input(
            "Identificação do imóvel",
            "Casa Residencial - Bairro Novo"
        )
        valor_compra = st.number_input(
            "Valor de compra (R$)", min_value=10000.0,
            value=220000.0, step=5000.0, format="%.2f"
        )
        perc_cartorio = st.number_input(
            "ITBI + escritura + registro (%)",
            min_value=0.0, max_value=15.0,
            value=4.0, step=0.5
        )
        custo_reforma = st.number_input(
            "Reforma / regularização (R$)",
            min_value=0.0, value=15000.0,
            step=1000.0, format="%.2f"
        )

    with st.expander("02 · Renda e despesas", expanded=True):
        aluguel_mensal = st.number_input(
            "Aluguel mensal estimado (R$)",
            min_value=0.0, value=1800.0,
            step=100.0, format="%.2f"
        )
        custos_mensais = st.number_input(
            "Custos mensais (R$)",
            min_value=0.0, value=150.0,
            step=50.0, format="%.2f"
        )

    with st.expander("03 · Projeções financeiras", expanded=True):
        prazo_anos = st.slider("Horizonte de análise (anos)", 1, 15, 5)
        valor_pos_reforma = st.number_input(
            "Valor estimado após reforma (R$)",
            min_value=10000.0, value=260000.0,
            step=5000.0, format="%.2f"
        )
        valorizacao_anual = st.slider(
            "Valorização anual estimada (%)", 0.0, 15.0, 6.0, 0.5
        )
        tma = st.slider(
            "TMA — taxa mínima de atratividade (% a.a.)",
            1.0, 25.0, 10.0, 0.5
        )

    st.divider()
    st.caption("As premissas são estimativas informadas pelo usuário.")


# =========================================================
# CÁLCULOS FINANCEIROS
# =========================================================

custo_cartorio = valor_compra * perc_cartorio / 100
inv_inicial = valor_compra + custo_cartorio + custo_reforma
aluguel_liq_anual = (aluguel_mensal - custos_mensais) * 12

# O valor pós-reforma é a base da projeção no ano zero.
valor_revenda = valor_pos_reforma * (
    (1 + valorizacao_anual / 100) ** prazo_anos
)

fluxos = [-inv_inicial] + [
    aluguel_liq_anual + (valor_revenda if ano == prazo_anos else 0)
    for ano in range(1, prazo_anos + 1)
]

vpl = calcular_vpl(tma / 100, fluxos)
tir = calcular_tir(fluxos)
pb_s = calcular_payback(fluxos, 0.0)
pb_d = calcular_payback(fluxos, tma / 100)

pb_s_txt = f"{pb_s:.2f} anos" if pb_s is not None else f"> {prazo_anos} anos"
pb_d_txt = f"{pb_d:.2f} anos" if pb_d is not None else f"> {prazo_anos} anos"

resultado_financeiro = classificar_resultado(vpl, tir, tma)

dados = {
    "nome_imovel": nome_imovel,
    "valor_compra": valor_compra,
    "perc_cartorio": perc_cartorio,
    "custo_reforma": custo_reforma,
    "inv_inicial": inv_inicial,
    "aluguel_mensal": aluguel_mensal,
    "custos_mensais": custos_mensais,
    "prazo_anos": prazo_anos,
    "valor_pos_reforma": valor_pos_reforma,
    "valor_revenda": valor_revenda,
    "valorizacao_anual": valorizacao_anual,
    "tma": tma,
    "pb_simples_txt": pb_s_txt,
    "pb_desc_txt": pb_d_txt,
}


# =========================================================
# CHECKLIST — VALORES INICIAIS PARA EXPORTAÇÃO
# =========================================================

terreno = 200.0
projecao = 110.0
to_max = 70.0
to_calc = (projecao / terreno) * 100

chk = [
    {"categoria": "Documental", "item": "Matrícula atualizada", "ok": False},
    {"categoria": "Documental", "item": "Certidão de ônus reais e ações conferida", "ok": False},
    {"categoria": "Documental", "item": "Situação do IPTU conferida", "ok": False},
    {"categoria": "Documental", "item": "Construção averbada / Habite-se conferido", "ok": False},
    {"categoria": "Planejamento urbano", "item": "Zoneamento compatível", "ok": False},
    {"categoria": "Planejamento urbano", "item": "Recuos conferidos", "ok": False},
    {"categoria": "Planejamento urbano", "item": "Área de risco / APP consultada", "ok": False},
    {
        "categoria": "Planejamento urbano",
        "item": "Limite da taxa de ocupação confirmado em fonte municipal ou profissional",
        "ok": False
    },
]

score = 0.0
qtd_ok = 0


# =========================================================
# NAVEGAÇÃO
# =========================================================

aba1, aba2, aba3, aba4 = st.tabs([
    "📘 Educação", "📊 Simulador", "🏛️ Checklist", "🤝 Experiências"
])


# =========================================================
# ABA EDUCAÇÃO
# =========================================================

with aba1:
    render_aba_cartilha()


# =========================================================
# ABA SIMULADOR
# =========================================================

with aba2:
    st.subheader("Análise econômico-financeira")
    st.caption(f"Imóvel analisado: {nome_imovel}")

    st.markdown(
        '<div class="note">Os indicadores são estimativas calculadas '
        'com base nas premissas informadas. Não garantem rentabilidade '
        'ou valorização futura.</div>',
        unsafe_allow_html=True
    )

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Investimento inicial", fmt_brl(inv_inicial),
        f"Custos de aquisição: {fmt_brl(custo_cartorio)}"
    )
    m2.metric(
        "VPL", fmt_brl(vpl),
        "Positivo" if vpl > 0 else ("Negativo" if vpl < 0 else "Nulo")
    )
    m3.metric(
        "TIR", f"{tir * 100:.2f}% a.a." if tir is not None else "N/D",
        f"TMA: {tma:.1f}% a.a."
    )
    m4.metric(
        "Payback descontado", pb_d_txt, f"Simples: {pb_s_txt}"
    )

    if resultado_financeiro == "Viabilidade indicativa":
        st.success(
            "**Viabilidade indicativa:** nas premissas informadas, "
            "o VPL é positivo e a TIR supera a TMA."
        )
    elif resultado_financeiro == "Atenção":
        st.warning(
            "**Atenção:** os indicadores não confirmam simultaneamente "
            "VPL positivo e TIR superior à TMA."
        )
    else:
        st.error(
            "**Resultado desfavorável:** o VPL é negativo ou não foi "
            "possível determinar a TIR."
        )

    st.markdown("#### Fluxo de caixa projetado")

    df = pd.DataFrame({
        "Ano": list(range(prazo_anos + 1)),
        "Fluxo de caixa (R$)": [round(f, 2) for f in fluxos],
        "Fluxo descontado (R$)": [
            round(f / ((1 + tma / 100) ** ano), 2)
            for ano, f in enumerate(fluxos)
        ],
    })
    df["Acumulado descontado (R$)"] = (
        df["Fluxo descontado (R$)"].cumsum().round(2)
    )

    g1, g2 = st.columns([1.15, 1])
    with g1:
        st.dataframe(df, use_container_width=True, hide_index=True)
    with g2:
        st.markdown("**Evolução dos fluxos descontados**")
        st.line_chart(
            df.set_index("Ano")[
                ["Fluxo descontado (R$)", "Acumulado descontado (R$)"]
            ]
        )

    with st.expander("Entenda os indicadores"):
        st.markdown("""
        - **VPL:** diferença entre o valor presente dos fluxos futuros
          e o investimento inicial, considerando a TMA.
        - **TIR:** taxa que torna o VPL igual a zero.
        - **Payback simples:** prazo estimado de recuperação sem desconto.
        - **Payback descontado:** prazo de recuperação considerando a TMA.
        """)

    with st.expander("Premissas e limitações"):
        st.markdown(f"""
        - O valor pós-reforma é a base da projeção no ano inicial.
        - A valorização estimada de **{valorizacao_anual:.1f}%** é aplicada
          de forma composta durante **{prazo_anos} anos**.
        - O modelo não considera automaticamente vacância, impostos,
          financiamento, seguros, custos de venda, inadimplência ou
          despesas extraordinárias.
        - A TIR pode não ser determinada para determinados fluxos.
        """)

    if aluguel_liq_anual < 0:
        st.warning(
            "Os custos mensais superam o aluguel estimado. "
            "O fluxo operacional anual está negativo."
        )

    st.caption(
        "Classificação indicativa, não representa recomendação de compra, "
        "venda ou investimento."
    )


# =========================================================
# ABA CHECKLIST
# =========================================================

with aba3:
    st.subheader("Checklist de regularização e planejamento urbano")
    st.caption(
        "Marque somente os itens cuja documentação, informação ou fonte "
        "tenha sido efetivamente conferida."
    )

    u1, u2 = st.columns(2)

    with u1:
        st.markdown("#### 📄 Documentação")
        c_mat = st.checkbox("Matrícula atualizada no Registro de Imóveis", key="ck_mat")
        c_onu = st.checkbox("Certidão de ônus reais e ações conferida", key="ck_onu")
        c_ipt = st.checkbox("Situação dos débitos de IPTU conferida", key="ck_ipt")
        c_hab = st.checkbox("Construção averbada / Habite-se conferido", key="ck_hab")

    with u2:
        st.markdown("#### 🏙️ Planejamento urbano")
        c_zon = st.checkbox("Zoneamento compatível com o uso pretendido", key="ck_zon")
        c_rec = st.checkbox("Recuos conforme legislação municipal conferidos", key="ck_rec")
        c_fun = st.checkbox("Área de risco / APP consultada", key="ck_fun")

        st.markdown("**Taxa de ocupação do terreno**")
        a1, a2, a3 = st.columns(3)

        terreno = a1.number_input(
            "Terreno (m²)", min_value=1.0, value=200.0,
            step=10.0, key="terreno"
        )
        projecao = a2.number_input(
            "Área térrea (m²)", min_value=0.0, value=110.0,
            step=5.0, key="projecao"
        )
        to_max = a3.number_input(
            "Limite TO (%)", min_value=1.0, max_value=100.0,
            value=70.0, step=5.0, key="to_max"
        )

        to_calc = (projecao / terreno) * 100

        if to_calc <= to_max:
            st.success(
                f"Taxa calculada: **{to_calc:.1f}%** · "
                f"Limite informado: {to_max:.1f}%"
            )
        else:
            st.error(
                f"Taxa calculada: **{to_calc:.1f}%** · "
                f"Acima do limite informado de {to_max:.1f}%"
            )

        st.caption(
            "O limite é informado pelo usuário. O sistema não consulta "
            "a legislação municipal nem confirma sua validade."
        )
        c_to_fonte = st.checkbox(
            "Limite confirmado em fonte municipal ou com profissional competente",
            key="ck_to_fonte"
        )

    # Somente itens efetivamente conferidos entram na pontuação.
    chk = [
        {"categoria": "Documental", "item": "Matrícula atualizada", "ok": c_mat},
        {"categoria": "Documental", "item": "Certidão de ônus reais e ações conferida", "ok": c_onu},
        {"categoria": "Documental", "item": "Situação do IPTU conferida", "ok": c_ipt},
        {"categoria": "Documental", "item": "Construção averbada / Habite-se conferido", "ok": c_hab},
        {"categoria": "Planejamento urbano", "item": "Zoneamento compatível", "ok": c_zon},
        {"categoria": "Planejamento urbano", "item": "Recuos conferidos", "ok": c_rec},
        {"categoria": "Planejamento urbano", "item": "Área de risco / APP consultada", "ok": c_fun},
        {
            "categoria": "Planejamento urbano",
            "item": "Limite da taxa de ocupação confirmado em fonte municipal ou profissional",
            "ok": c_to_fonte
        },
    ]

    qtd_ok = sum(item["ok"] for item in chk)
    score = qtd_ok / len(chk) * 100

    st.divider()
    r1, r2 = st.columns([1, 2])

    with r1:
        st.metric(
            "Itens informados como conferidos",
            f"{qtd_ok}/{len(chk)}", f"{score:.0f}%"
        )
        st.progress(score / 100)

    with r2:
        st.info(
            "**Atenção:** o percentual representa apenas o preenchimento "
            "do checklist. Não certifica a regularidade jurídica, "
            "registral ou urbanística do imóvel."
        )

    st.markdown("#### Resultado integrado preliminar")

    if resultado_financeiro == "Viabilidade indicativa" and score == 100:
        st.success(
            "Os indicadores financeiros são favoráveis nas premissas "
            "informadas e todos os itens foram marcados como conferidos. "
            "Ainda é necessária validação independente."
        )
    elif resultado_financeiro == "Viabilidade indicativa":
        st.warning(
            "Os indicadores financeiros são favoráveis nas premissas "
            "informadas, mas há itens do checklist ainda não conferidos."
        )
    else:
        st.warning(
            "A análise financeira requer revisão. Confira também os "
            "documentos e informações urbanísticas."
        )

    st.caption(
        "A plataforma não consulta cartórios, prefeituras, certidões, "
        "legislação ou bases oficiais."
    )

    st.markdown("""
    <div class="professional">
        <strong>Precisa de uma análise mais aprofundada?</strong><br>
        Responsável pela análise preliminar: Paulo Kenato Gomes Francisco Carvalho.
        Questões de avaliação e intermediação devem ser encaminhadas a corretor
        habilitado; questões jurídicas, a advogado; e questões técnicas ou
        urbanísticas, a engenheiro, arquiteto ou órgão municipal competente.
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# ABA EXPERIÊNCIAS
# =========================================================

with aba4:
    render_aba_troca_experiencia()


# =========================================================
# EXPORTAÇÃO
# =========================================================

st.divider()
st.markdown("### 📥 Exportar análise")
st.caption("Os arquivos refletem os dados e resultados desta simulação.")

dl1, dl2 = st.columns(2)

with dl1:
    st.download_button(
        "📄 Baixar relatório em PDF",
        data=gerar_pdf(dados, vpl, tir, score, to_calc, to_max, chk),
        file_name="Relatorio_Viabilidade_Imobiliaria.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

with dl2:
    st.download_button(
        "📊 Baixar planilha Excel",
        data=gerar_excel(
            dados, fluxos, chk, to_calc, to_max, vpl, tir, score
        ),
        file_name="Planilha_Viabilidade_Imobiliaria.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )


# =========================================================
# RODAPÉ
# =========================================================

st.divider()
st.caption(
    "Projeto acadêmico · Laboratório de Projetos Inovadores · "
    "Gestão em Negócios Imobiliários"
)
st.caption(
    "Desenvolvimento: Paulo Kenato Gomes Francisco Carvalho · "
    "Matrícula: 01870493"
)
st.caption(
    "Ferramenta de apoio à análise preliminar. "
    "Não substitui avaliação ou orientação de profissional habilitado."
    )
