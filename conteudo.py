import pandas as pd
import streamlit as st


def render_aba_cartilha():
    st.subheader("📘 Educação Financeira, Direito Imobiliário e Planejamento Urbano")
    st.info(
        "Unimos **Engenharia de Custos**, **Direito Imobiliário (Código Civil)** e **Planejamento Urbano** "
        "para orientar compras e investimentos imobiliários seguros."
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 💰 1. Educação Financeira Imobiliária")
        with st.expander("📌 Custos Ocultos na Aquisição", expanded=True):
            st.markdown(
                "O custo real vai além do anúncio. Some sempre:\n"
                "- **ITBI, escritura e registro** (~3% a 5% do valor);\n"
                "- **Reformas e regularização** (averbação ou Habite-se);\n"
                "- **Custos recorrentes** (IPTU, manutenção e vacância)."
            )
        with st.expander("📈 VPL, TIR e Payback"):
            st.markdown(
                "- **VPL (Valor Presente Líquido):** traz ganhos futuros para hoje descontando a **TMA**. "
                "**VPL > 0** indica negócio viável; **VPL <= 0** pede renegociação.\n"
                "- **TIR (Taxa Interna de Retorno):** rentabilidade anual real do imóvel (ideal: **TIR > TMA**).\n"
                "- **Payback (Simples e Descontado):** anos para recuperar o capital investido (o descontado considera o valor do dinheiro no tempo)."
            )
        with st.expander("🗺️ Plano Diretor, Zoneamento e Taxa de Ocupação"):
            st.markdown(
                "Regido pelo **Estatuto da Cidade (Lei nº 10.257/2001)**:\n"
                "- **Zoneamento:** define usos permitidos no bairro (residencial, comercial ou misto);\n"
                "- **Taxa de Ocupação (TO):** **(Área térreo ÷ Terreno) × 100**. Exceder o limite trava o **Habite-se** e financiamentos."
            )

    with c2:
        st.markdown("### ⚖️ 2. Direito Civil e Direito Imobiliário na Prática")
        with st.expander("🏛️ Regra de Ouro: Proprietário x Posseiro (Código Civil)", expanded=True):
            st.markdown(
                "O **Direito Imobiliário** nasce no **Direito Civil** (Livro III — Direito das Coisas, Lei nº 10.406/2002). "
                "Pelo **Art. 1.245 do Código Civil**, a propriedade só se transfere com o **registro do título na matrícula** "
                "do Cartório de Registro de Imóveis.\n\n"
                "- **Proprietário (Art. 1.228):** tem o nome registrado na matrícula. Possui o direito pleno de **usar, gozar, dispor e reaver** "
                "o bem, podendo financiar, dar em garantia e vender com segurança jurídica.\n"
                "- **Posseiro (Art. 1.196):** exerce o poder de fato sobre o imóvel (mora, aluga ou cuida), mas **não tem registro na matrícula** "
                "— caso típico de quem compra só com *contrato de gaveta* ou recibo.\n"
                "- **Risco financeiro e legal:** sem registro, o bem segue legalmente em nome do antigo dono (sujeito a penhora por dívidas dele), "
                "não aceita financiamento bancário e sofre deságio na revenda."
            )
        with st.expander("📜 Usucapião: quando a posse se transforma em propriedade", expanded=True):
            st.markdown(
                "A **usucapião** (Arts. 1.238 a 1.244 do Código Civil) é o meio legal pelo qual o **posseiro** pode conquistar "
                "a **propriedade formal** e registrar matrícula, efetivando a **função social da propriedade**.\n\n"
                "- **Requisitos essenciais:** posse **mansa, pacífica e contínua** (sem oposição) com **ânimo de dono** (*animus domini*) pelo prazo legal.\n"
                "- **Modalidades comuns:** *Especial Urbana* (5 anos, até 250 m², moradia e único imóvel), "
                "*Ordinária* (10 anos com justo título e boa-fé) e *Extraordinária* (15 anos, ou 10 anos com moradia/obras).\n"
                "- **Vias de regularização:** **judicial** ou **extrajudicial** (direto em cartório — Art. 216-A da Lei de Registros Públicos, "
                "mais ágil sem litígio, com advogado e planta técnica). *Atenção: bens públicos não podem ser usucapidos.*"
            )

    st.divider()
    st.markdown("### 🤝 Conhecimento Técnico e o Papel do Corretor de Imóveis (CRECI)")
    st.warning(
        "**Atenção:** esta ferramenta apoia a triagem inicial, mas **não substitui o Corretor de Imóveis credenciado (CRECI)**.\n\n"
        "1. **Avaliação Real de Mercado:** evita pagar acima do valor justo por m²;\n"
        "2. **Propriedade x Posse:** analisa matrícula, certidões e identifica se o bem exige regularização ou usucapião (com suporte jurídico);\n"
        "3. **Crédito e Valorização:** garante contratos seguros, viabiliza financiamento bancário e protege o valor de revenda."
    )


def render_aba_troca_experiencia():
    st.subheader("🤝 Troca de Experiência e Aprimoramento Prático")
    st.caption("Conecta conhecimento acadêmico (Gestão em Negócios Imobiliários) a investidores, compradores e corretores.")

    col_q, col_f = st.columns([1.1, 1])

    with col_q:
        st.markdown("#### 🧠 Teste Rápido: Aplique o Conhecimento Técnico")
        q1 = st.radio(
            "1) Imóvel com VPL negativo (-R$ 12.000) a TMA de 10% a.a. indica que:",
            [
                "O negócio é ótimo, pois imóvel sempre valoriza.",
                "O retorno está abaixo da TMA; deve-se renegociar o preço ou rever custos.",
                "O imóvel está apenas com IPTU atrasado.",
            ],
            index=None, key="quiz_q1",
        )
        if q1:
            (st.success if "renegociar" in q1 else st.error)(
                "Correto! VPL negativo indica retorno abaixo da sua TMA."
                if "renegociar" in q1 else "Atenção: VPL negativo mostra inviabilidade frente à TMA."
            )

        q2 = st.radio(
            "2) Qual a diferença entre 'contrato de gaveta' e escritura registrada na matrícula?",
            [
                "Nenhuma, ambos tornam o comprador proprietário pleno.",
                "Sem registro há apenas posse (posseiro); só o registro na matrícula (Art. 1.245 CC) transfere a propriedade.",
                "O contrato de gaveta já libera financiamento bancário.",
            ],
            index=None, key="quiz_q2",
        )
        if q2:
            (st.success if "posseiro" in q2 else st.error)(
                "Correto! Sem registro há apenas posse, podendo exigir regularização ou usucapião."
                if "posseiro" in q2 else "Atenção: pelo Art. 1.245 do Código Civil, só o registro transfere a propriedade."
            )

        q3 = st.radio(
            "3) Por que o Corretor de Imóveis (CRECI) complementa esta calculadora?",
            [
                "Valida preço de mercado, checa matrícula/posse e conduz negociação segura.",
                "Apenas abre o imóvel para visita.",
                "É dispensável quando o VPL é positivo.",
            ],
            index=None, key="quiz_q3",
        )
        if q3:
            (st.success if "Valida" in q3 else st.error)(
                "Correto! Análise financeira + assessoria técnica de um corretor reduzem riscos."
                if "Valida" in q3 else "Atenção: VPL positivo não elimina riscos jurídicos nem de precificação."
            )

    with col_f:
        st.markdown("#### 💬 Registro de Troca de Experiência")
        if "registros_troca" not in st.session_state:
            st.session_state.registros_troca = []

        with st.form("form_troca_experiencia", clear_on_submit=True):
            perfil = st.selectbox("Seu perfil", ["Pequeno Investidor", "Comprador de 1º Imóvel", "Corretor de Imóveis", "Estudante / Área"])
            cidade = st.text_input("Cidade / Bairro", value="Carpina - PE")
            tema = st.selectbox(
                "Tema de maior utilidade ou dúvida",
                ["VPL, TIR e Payback", "Plano Diretor e Taxa de Ocupação", "Proprietário x Posseiro e Usucapião", "Corretor e Financiamento"],
            )
            nota = st.slider("Clareza didática (1 a 5)", 1, 5, 5)
            relato = st.text_area("Experiência prática ou sugestão de melhoria:", height=80)
            if st.form_submit_button("Registrar Interação", use_container_width=True):
                st.session_state.registros_troca.append({
                    "Perfil": perfil, "Local": cidade, "Tema": tema, "Nota": nota,
                    "Relato": relato.strip() or "Ferramenta testada e validada.",
                })
                st.success("Interação registrada!")

        if st.session_state.registros_troca:
            df_reg = pd.DataFrame(st.session_state.registros_troca)
            st.dataframe(df_reg, use_container_width=True, hide_index=True)
            st.download_button(
                "📥 Exportar Registros (.csv)",
                df_reg.to_csv(index=False).encode("utf-8-sig"),
                "Registros_Troca_Experiencia.csv", "text/csv", use_container_width=True,
            )
        else:
            st.info("Preencha o formulário para registrar a troca de experiência e exportar o CSV.")
