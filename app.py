
import pandas as pd
import streamlit as st

from motor import (
    calcular_vpl,
    calcular_tir,
    calcular_payback,
    fmt_brl,
    gerar_pdf,
    classificar_resultado,
)
from planilha import gerar_excel
from conteudo import (
    render_aba_cartilha,
    render_aba_troca_experiencia,
)


# =========================================================
# CONFIGURAÇÃO
# =========================================================

st.set_page_config(
    page_title="Inteligência para Decisões Imobiliárias",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# ESTILO VISUAL
# =========================================================

st.markdown(
    """
    <style>
    :root {
        --navy: #17365D;
        --blue: #2864A5;
        --green: #18866B;
        --ink: #263445;
        --muted: #52647A;
        --line: #DCE5EF;
        --surface: #FFFFFF;
        --canvas: #F4F7FB;
    }

    .stApp {
        background: var(--canvas);
        color: var(--ink);
    }

    .block-container {
        max-width: 1440px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: var(--navy);
        letter-spacing: -.4px;
    }

    h1 {
        font-size: clamp(1.55rem, 3vw, 2.25rem) !important;
        font-weight: 760 !important;
    }

    h2 {
        font-size: 1.4rem !important;
    }

    h3 {
        font-size: 1.08rem !important;
    }

    p, li, label {
        color: var(--ink);
    }

    small,
    [data-testid="stCaptionContainer"] {
        color: var(--muted);
    }

    [data-testid="stSidebar"] {
        background: #FFFFFF;
        border-right: 1px solid var(--line);
    }

    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: var(--navy);
    }

    /* Cards de indicadores */

    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid var(--line);
        border-radius: 14px;
        padding: 16px;
        min-height: 112px;
        box-shadow: 0 3px 10px rgba(23, 54, 93, .06);
    }

    [data-testid="stMetricLabel"] {
        color: #42566F !important;
        font-weight: 700 !important;
        font-size: .88rem !important;
    }

    [data-testid="stMetricValue"] {
        color: #17365D !important;
        font-weight: 800 !important;
        font-size: clamp(1rem, 2vw, 1.65rem) !important;
        overflow-wrap: anywhere;
    }

    [data-testid="stMetricDelta"] {
        font-weight: 700 !important;
        font-size: .78rem !important;
    }

    /* Abas e expansores */

    div[data-testid="stExpander"] {
        background: #FFFFFF;
        border: 1px solid var(--line);
        border-radius: 12px;
    }

    div[data-testid="stTabs"] button[role="tab"] {
        font-weight: 700;
        padding-top: 11px;
        padding-bottom: 11px;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        border-radius: 10px;
        overflow: hidden;
    }

    div.stButton > button,
    div.stDownloadButton > button {
        border-radius: 9px;
        font-weight: 700;
        min-height: 42px;
    }

    div[data-testid="stAlert"] {
        border-radius: 11px;
    }

    /* Cabeçalho */

    .hero {
        background: linear-gradient(110deg, #17365D, #285B8F);
        color: #FFFFFF;
        padding: 23px 25px;
        border-radius: 16px;
        margin-bottom: 18px;
    }

    .hero h2 {
        color: #FFFFFF !important;
        margin: 0 0 7px;
    }

    .hero p {
        color: #F0F5FA !important;
        margin: 0;
        line-height: 1.5;
    }

    /* Avisos informativos */

    .note {
        background: #EAF2FA;
        border-left: 4px solid #2864A5;
        padding: 13px 15px;
        border-radius: 8px;
        margin: 8px 0 17px;
        color: #17365D;
        line-height: 1.5;
    }

    .professional {
        background: #EDF6F2;
        border: 1px solid #CFE5D9;
        border-radius: 12px;
        padding: 15px;
        margin: 12px 0;
        color: #174F3E;
        line-height: 1.55;
    }

    .professional strong {
        color: #145B45;
    }

    /* Cards de resultado */

    .status-card {
        padding: 15px 17px;
        border-radius: 12px;
        border: 1px solid;
        margin: 13px 0 18px;
        line-height: 1.55;
        font-size: .94rem;
    }

    .status-card strong {
        display: block;
        font-size: 1rem;
        margin-bottom: 4px;
    }

    .status-success {
        background: #EAF6EF;
        border-color: #A8D7BA;
        color: #155B35;
    }

    .status-success strong {
        color: #155B35;
    }

    .status-warning {
        background: #FFF6E5;
        border-color: #EACB83;
        color: #744B08;
    }

    .status-warning strong {
        color: #744B08;
    }

    .status-danger {
        background: #FCEEEE;
        border-color: #E7B4B4;
        color: #8A2929;
    }

    .status-danger strong {
        color: #8A2929;
    }

    .status-info {
        background: #EAF2FA;
        border-color: #B9CFE5;
        color: #17365D;
    }

    .status-info strong {
        color: #17365D;
    }

    @media (max-width: 768px) {
        .block-container {
            padding: 1rem .85rem 2rem;
        }

        [data-testid="stMetric"] {
            padding: 11px;
            min-height: 96px;
        }

        div[data-testid="stTabs"] button[role="tab"] {
            font-size: .75rem;
            padding: 8px 3px;
        }

        .hero {
            padding: 17px;
        }

        .status-card {
            padding: 12px;
        }
    }
    

/* ===== CORREÇÃO FINAL DE CONTRASTE ===== */

/* Avisos e cartões: fundo claro e texto escuro */
.note {
    background: #EAF2FA !important;
    color: #17365D !important;
}

.professional {
    background: #EDF6F2 !important;
    color: #174F3E !important;
}

.status-success {
    background: #EAF6EF !important;
    color: #155B35 !important;
}

.status-warning {
    background: #FFF6E5 !important;
    color: #744B08 !important;
}

.status-danger {
    background: #FCEEEE !important;
    color: #8A2929 !important;
}

.status-info {
    background: #EAF2FA !important;
    color: #17365D !important;
}

.note *,
.professional *,
.status-success *,
.status-warning *,
.status-danger *,
.status-info * {
    color: inherit !important;
}

/* Cabeçalhos dos expansores */
div[data-testid="stExpander"] {
    background: #FFFFFF !important;
    color: #263445 !important;
}

div[data-testid="stExpander"] details summary {
    background: #FFFFFF !important;
    color: #17365D !important;
}

div[data-testid="stExpander"] details summary p,
div[data-testid="stExpander"] details summary span,
div[data-testid="stExpander"] details summary svg {
    color: #17365D !important;
    fill: #17365D !important;
}

/* Conteúdo interno dos expansores */
div[data-testid="stExpander"] details > div {
    background: #FFFFFF !important;
    color: #263445 !important;
}

/* Alertas nativos do Streamlit */
div[data-testid="stAlert"] {
    background: #EAF2FA !important;
    color: #17365D !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #17365D !important;
}

/* Botões de ação e exportação */
div.stButton > button,
div.stDownloadButton > button,
div[data-testid="stFormSubmitButton"] button {
    background: #17365D !important;
    color: #FFFFFF !important;
    border: 1px solid #17365D !important;
}

div.stButton > button *,
div.stDownloadButton > button *,
div[data-testid="stFormSubmitButton"] button * {
    color: #FFFFFF !important;
}
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# FUNÇÃO VISUAL DOS CARDS
# =========================================================

def exibir_card_resultado(tipo, titulo, mensagem):
    """Exibe um card de resultado com contraste e leitura aprimorados."""

    classes = {
        "success": "status-success",
        "warning": "status-warning",
        "danger": "status-danger",
        "info": "status-info",
    }

    classe = classes.get(tipo, "status-info")

    st.markdown(
        f"""
        <div class="status-card {classe}">
            <strong>{titulo}</strong>
            {mensagem}
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# APRESENTAÇÃO
# =========================================================

st.markdown(
    """
    <div class="hero">
        <h2>🏠 Inteligência para decisões imobiliárias</h2>
        <p>
            Informação financeira, educação imobiliária e análise
            preliminar para apoiar decisões mais conscientes sobre imóveis.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(
    "Laboratório de Projetos Inovadores · Gestão em Negócios Imobiliários"
)

with st.expander("Sobre o projeto", expanded=False):
    st.write(
        "Ferramenta acadêmica de apoio à análise inicial de imóveis, "
        "com simulação financeira, conteúdos educativos e checklist "
        "preliminar documental e urbanístico."
    )

    st.markdown(
        """
        **Desenvolvimento e análise preliminar:**

        Paulo Kenato Gomes Francisco Carvalho

        Matrícula acadêmica: 01870493
        """
    )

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
            "Casa Residencial - Bairro Novo",
        )

        valor_compra = st.number_input(
            "Valor de compra (R$)",
            min_value=10000.0,
            value=220000.0,
            step=5000.0,
            format="%.2f",
        )

        perc_cartorio = st.number_input(
            "ITBI + escritura + registro (%)",
            min_value=0.0,
            max_value=15.0,
            value=4.0,
            step=0.5,
        )

        custo_reforma = st.number_input(
            "Reforma / regularização (R$)",
            min_value=0.0,
            value=15000.0,
            step=1000.0,
            format="%.2f",
        )

    with st.expander("02 · Renda e despesas", expanded=True):
        aluguel_mensal = st.number_input(
            "Aluguel mensal estimado (R$)",
            min_value=0.0,
            value=1800.0,
            step=100.0,
            format="%.2f",
        )

        custos_mensais = st.number_input(
            "Custos mensais (R$)",
            min_value=0.0,
            value=150.0,
            step=50.0,
            format="%.2f",
        )

    with st.expander("03 · Projeções financeiras", expanded=True):
        prazo_anos = st.slider(
            "Horizonte de análise (anos)",
            1,
            15,
            5,
        )

        valor_pos_reforma = st.number_input(
            "Valor estimado após reforma (R$)",
            min_value=10000.0,
            value=260000.0,
            step=5000.0,
            format="%.2f",
        )

        valorizacao_anual = st.slider(
            "Valorização anual estimada (%)",
            0.0,
            15.0,
            6.0,
            0.5,
        )

        tma = st.slider(
            "TMA — taxa mínima de atratividade (% a.a.)",
            1.0,
            25.0,
            10.0,
            0.5,
        )

    st.divider()
    st.caption("As premissas são estimativas informadas pelo usuário.")


# =========================================================
# CÁLCULOS FINANCEIROS
# =========================================================

custo_cartorio = valor_compra * perc_cartorio / 100
inv_inicial = valor_compra + custo_cartorio + custo_reforma

aluguel_liq_anual = (aluguel_mensal - custos_mensais) * 12

# O valor pós-reforma é a base da projeção no ano inicial.
valor_revenda = valor_pos_reforma * (
    (1 + valorizacao_anual / 100) ** prazo_anos
)

fluxos = [-inv_inicial] + [
    aluguel_liq_anual + (
        valor_revenda if ano == prazo_anos else 0
    )
    for ano in range(1, prazo_anos + 1)
]

vpl = calcular_vpl(tma / 100, fluxos)
tir = calcular_tir(fluxos)

pb_s = calcular_payback(fluxos, 0.0)
pb_d = calcular_payback(fluxos, tma / 100)

pb_s_txt = (
    f"{pb_s:.2f} anos"
    if pb_s is not None
    else f"> {prazo_anos} anos"
)

pb_d_txt = (
    f"{pb_d:.2f} anos"
    if pb_d is not None
    else f"> {prazo_anos} anos"
)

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
    {
        "categoria": "Documental",
        "item": "Matrícula atualizada",
        "ok": False,
    },
    {
        "categoria": "Documental",
        "item": "Certidão de ônus reais e ações conferida",
        "ok": False,
    },
    {
        "categoria": "Documental",
        "item": "Situação do IPTU conferida",
        "ok": False,
    },
    {
        "categoria": "Documental",
        "item": "Construção averbada / Habite-se conferido",
        "ok": False,
    },
    {
        "categoria": "Planejamento urbano",
        "item": "Zoneamento compatível",
        "ok": False,
    },
    {
        "categoria": "Planejamento urbano",
        "item": "Recuos conferidos",
        "ok": False,
    },
    {
        "categoria": "Planejamento urbano",
        "item": "Área de risco / APP consultada",
        "ok": False,
    },
    {
        "categoria": "Planejamento urbano",
        "item": (
            "Limite da taxa de ocupação confirmado "
            "em fonte municipal ou profissional"
        ),
        "ok": False,
    },
]

score = 0.0
qtd_ok = 0


# =========================================================
# NAVEGAÇÃO
# =========================================================

aba1, aba2, aba3, aba4 = st.tabs(
    [
        "📘 Educação",
        "📊 Simulador",
        "🏛️ Checklist",
        "🤝 Experiências",
    ]
)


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
        """
        <div class="note">
            Os indicadores são estimativas calculadas com base nas
            premissas informadas. Não garantem rentabilidade ou
            valorização futura.
        </div>
        """,
        unsafe_allow_html=True,
    )

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Investimento inicial",
        fmt_brl(inv_inicial),
        f"Custos de aquisição: {fmt_brl(custo_cartorio)}",
    )

    m2.metric(
        "VPL",
        fmt_brl(vpl),
        "Positivo" if vpl > 0 else (
            "Negativo" if vpl < 0 else "Nulo"
        ),
    )

    m3.metric(
        "TIR",
        f"{tir * 100:.2f}% a.a." if tir is not None else "N/D",
        f"TMA: {tma:.1f}% a.a.",
    )

    m4.metric(
        "Payback descontado",
        pb_d_txt,
        f"Simples: {pb_s_txt}",
    )

    # Resultado financeiro com cores e contraste próprios.

    if resultado_financeiro == "Viabilidade indicativa":
        exibir_card_resultado(
            "success",
            "Viabilidade indicativa",
            "Nas premissas informadas, o VPL é positivo e a TIR "
            "supera a TMA. O resultado não representa garantia "
            "de retorno nem recomendação de investimento.",
        )

    elif resultado_financeiro == "Atenção":
        exibir_card_resultado(
            "warning",
            "Atenção aos indicadores",
            "Os indicadores não confirmam simultaneamente VPL "
            "positivo e TIR superior à TMA. Revise as premissas "
            "e avalie os riscos envolvidos.",
        )

    else:
        exibir_card_resultado(
            "danger",
            "Resultado desfavorável",
            "O VPL é negativo ou não foi possível determinar a TIR "
            "nas condições analisadas. Reavalie os valores e as "
            "premissas da simulação.",
        )

    st.markdown("#### Fluxo de caixa projetado")

    df = pd.DataFrame(
        {
            "Ano": list(range(prazo_anos + 1)),
            "Fluxo de caixa (R$)": [
                round(f, 2) for f in fluxos
            ],
            "Fluxo descontado (R$)": [
                round(
                    f / ((1 + tma / 100) ** ano),
                    2,
                )
                for ano, f in enumerate(fluxos)
            ],
        }
    )

    df["Acumulado descontado (R$)"] = (
        df["Fluxo descontado (R$)"].cumsum().round(2)
    )

    g1, g2 = st.columns([1.15, 1])

    with g1:
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
        )

    with g2:
        st.markdown("**Evolução dos fluxos descontados**")

        st.line_chart(
            df.set_index("Ano")[
                [
                    "Fluxo descontado (R$)",
                    "Acumulado descontado (R$)",
                ]
            ]
        )

    with st.expander("Entenda os indicadores"):
        st.markdown(
            """
            - **VPL:** diferença entre o valor presente dos fluxos
              futuros e o investimento inicial, considerando a TMA.
            - **TIR:** taxa que torna o VPL igual a zero.
            - **Payback simples:** prazo estimado de recuperação
              sem desconto dos fluxos.
            - **Payback descontado:** prazo de recuperação
              considerando a TMA.
            """
        )

    with st.expander("Premissas e limitações"):
        st.markdown(
            f"""
            - O valor pós-reforma é a base da projeção no ano inicial.
            - A valorização estimada de **{valorizacao_anual:.1f}%**
              é aplicada de forma composta durante **{prazo_anos} anos**.
            - O modelo não considera automaticamente vacância,
              impostos, financiamento, seguros, custos de venda,
              inadimplência ou despesas extraordinárias.
            - A TIR pode não ser determinada para determinados fluxos.
            - Os valores projetados não representam avaliação
              profissional de mercado.
            """
        )

    if aluguel_liq_anual < 0:
        exibir_card_resultado(
            "warning",
            "Fluxo operacional negativo",
            "Os custos mensais superam o aluguel estimado. "
            "O resultado operacional anual está negativo, "
            "antes de considerar outros custos eventuais.",
        )

    st.caption(
        "Classificação indicativa. Não representa recomendação "
        "de compra, venda ou investimento."
    )


# =========================================================
# ABA CHECKLIST
# =========================================================

with aba3:
    st.subheader("Checklist de regularização e planejamento urbano")

    st.caption(
        "Marque somente os itens cuja documentação, informação "
        "ou fonte tenha sido efetivamente conferida."
    )

    u1, u2 = st.columns(2)

    with u1:
        st.markdown("#### 📄 Documentação")

        c_mat = st.checkbox(
            "Matrícula atualizada no Registro de Imóveis",
            key="ck_mat",
        )

        c_onu = st.checkbox(
            "Certidão de ônus reais e ações conferida",
            key="ck_onu",
        )

        c_ipt = st.checkbox(
            "Situação dos débitos de IPTU conferida",
            key="ck_ipt",
        )

        c_hab = st.checkbox(
            "Construção averbada / Habite-se conferido",
            key="ck_hab",
        )

    with u2:
        st.markdown("#### 🏙️ Planejamento urbano")

        c_zon = st.checkbox(
            "Zoneamento compatível com o uso pretendido",
            key="ck_zon",
        )

        c_rec = st.checkbox(
            "Recuos conforme legislação municipal conferidos",
            key="ck_rec",
        )

        c_fun = st.checkbox(
            "Área de risco / APP consultada",
            key="ck_fun",
        )

        st.markdown("**Taxa de ocupação do terreno**")

        a1, a2, a3 = st.columns(3)

        terreno = a1.number_input(
            "Terreno (m²)",
            min_value=1.0,
            value=200.0,
            step=10.0,
            key="terreno",
        )

        projecao = a2.number_input(
            "Área térrea (m²)",
            min_value=0.0,
            value=110.0,
            step=5.0,
            key="projecao",
        )

        to_max = a3.number_input(
            "Limite TO (%)",
            min_value=1.0,
            max_value=100.0,
            value=70.0,
            step=5.0,
            key="to_max",
        )

        to_calc = (projecao / terreno) * 100

        if to_calc <= to_max:
            exibir_card_resultado(
                "success",
                "Taxa calculada dentro do limite informado",
                f"Taxa calculada: {to_calc:.1f}% · "
                f"Limite informado: {to_max:.1f}%. "
                "A comparação depende da validade do limite utilizado.",
            )
        else:
            exibir_card_resultado(
                "danger",
                "Taxa calculada acima do limite informado",
                f"Taxa calculada: {to_calc:.1f}% · "
                f"Limite informado: {to_max:.1f}%. "
                "Verifique os parâmetros urbanísticos aplicáveis.",
            )

        st.caption(
            "O limite é informado pelo usuário. O sistema não consulta "
            "a legislação municipal nem confirma sua validade."
        )

        c_to_fonte = st.checkbox(
            "Limite confirmado em fonte municipal ou com "
            "profissional competente",
            key="ck_to_fonte",
        )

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
            "ok": c_to_fonte,
        },
    ]

    qtd_ok = sum(item["ok"] for item in chk)
    score = qtd_ok / len(chk) * 100

    st.divider()
    r1, r2 = st.columns([1, 2])

    with r1:
        st.metric(
            "Itens informados como conferidos",
            f"{qtd_ok}/{len(chk)}",
            f"{score:.0f}%",
        )
        st.progress(score / 100)

    with r2:
        exibir_card_resultado(
            "info",
            "Importante sobre a pontuação",
            "O percentual representa apenas o preenchimento do checklist. "
            "Não certifica a regularidade jurídica, registral ou urbanística.",
        )

    st.markdown("#### Resultado integrado preliminar")

    if resultado_financeiro == "Viabilidade indicativa" and score == 100:
        exibir_card_resultado(
            "success",
            "Indicadores favoráveis e checklist preenchido",
            "Os indicadores são favoráveis nas premissas informadas. "
            "Todos os itens foram marcados como conferidos, mas ainda "
            "é necessária validação independente.",
        )
    elif resultado_financeiro == "Viabilidade indicativa":
        exibir_card_resultado(
            "warning",
            "Indicadores financeiros favoráveis",
            "Há itens do checklist ainda não conferidos. "
            "A análise documental e urbanística permanece necessária.",
        )
    else:
        exibir_card_resultado(
            "warning",
            "Análise requer atenção",
            "A análise financeira requer revisão. Confira também "
            "os documentos e as informações urbanísticas.",
        )

    st.caption(
        "A plataforma não consulta cartórios, prefeituras, certidões, "
        "legislação ou bases oficiais."
    )

    st.markdown(
        """
        <div class="professional">
            <strong>Precisa de uma análise mais aprofundada?</strong><br>
            Responsável pelo desenvolvimento e pela análise preliminar:
            Paulo Kenato Gomes Francisco Carvalho.<br>
            Questões de avaliação e intermediação devem ser encaminhadas
            a corretor de imóveis habilitado; questões jurídicas, a
            advogado; e questões técnicas ou urbanísticas, a engenheiro,
            arquiteto ou órgão municipal competente.
        </div>
        """,
        unsafe_allow_html=True,
    )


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
