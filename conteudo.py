import pandas as pd
import streamlit as st


def render_aba_cartilha():
    st.subheader("📘 Educação Financeira, Direito Imobiliário e Planejamento Urbano")
    st.info(
        "Esta cartilha interativa une **Engenharia de Custos**, **Direito Imobiliário (Código Civil)** e "
        "**Planejamento Urbano** para ajudar famílias e pequenos investidores a comprar e regularizar imóveis com segurança."
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 💰 1. Educação Financeira Imobiliária")
        with st.expander("📌 Custos Ocultos na Aquisição (O preço real do imóvel)", expanded=True):
            st.markdown(
                "O investimento inicial **não é apenas o valor anunciado**. Some sempre:\n"
                "- **ITBI** (imposto de transmissão), **escritura** e **registro** (~3% a 5% do imóvel);\n"
                "- **Reformas e regularização** (pintura, elétrica, averbação ou Habite-se);\n"
                "- **Custos recorrentes** (IPTU, manutenção e eventual vacância)."
            )
        with st.expander("📈 VPL — Valor Presente Líquido (e a TMA)", expanded=True):
            st.markdown(
                "Traz todos os aluguéis e o valor futuro de revenda para o **dinheiro de hoje**, "
                "descontando a sua **TMA** (Taxa Mínima de Atratividade — ex.: rendimento da renda fixa/Selic).\n"
                "- **VPL positivo (> R$ 0):** gera ganho real acima da TMA (**negócio viável**).\n"
                "- **VPL igual a zero:** empata com a aplicação financeira de referência.\n"
                "- **VPL negativo (< R$ 0):** o retorno não compensa o risco (**renegocie o preço**)."
            )
        with st.expander("📊 TIR — Taxa Interna de Retorno"):
            st.markdown(
                "Mostra qual é a **rentabilidade anual real (%)** do imóvel somando aluguéis líquidos e valorização.\n"
                "- Regra prática: compare sempre a **TIR** com a **TMA**.\n"
                "- Se **TIR > TMA**, o imóvel rende mais do que a alternativa financeira escolhida."
            )
        with st.expander("⏳ Payback Simples x Payback Descontado"):
            st.markdown(
                "Indica em **quantos anos** o capital total investido retorna para o seu bolso.\n"
                "- **Payback Simples:** soma os retornos sem descontar o efeito dos juros no tempo.\n"
                "- **Payback Descontado:** considera o valor do dinheiro no tempo pela TMA (mais rigoroso e realista)."
            )

    with c2:
        st.markdown("### ⚖️ 2. Planejamento Urbano e Direito Imobiliário")
        with st.expander("🗺️ Plano Diretor, Zoneamento e Taxa de Ocupação"):
            st.markdown(
                "Previsto no **Estatuto da Cidade (Lei nº 10.257/2001)**, o Plano Diretor organiza o solo urbano:\n"
                "- **Zoneamento:** define o uso permitido no bairro (residencial, comercial ou misto);\n"
                "- **Taxa de Ocupação (TO):** **(Área no térreo ÷ Terreno) × 100**. Construir acima do limite trava o **Habite-se** e financiamentos."
            )
        with st.expander("🏛️ Direito Civil: Proprietário x Posseiro (Art. 1.245 CC)", expanded=True):
            st.markdown(
                "O **Direito Imobiliário** fundamenta-se no **Direito Civil** (Direito das Coisas — Lei nº 10.406/2002). "
                "Pelo **Art. 1.245 do Código Civil**, a propriedade só se transfere com o **registro do título na matrícula** "
                "do Cartório de Registro de Imóveis.\n\n"
                "- **Proprietário (Art. 1.228):** nome na matrícula; direito pleno de **usar, gozar, dispor e reaver**, com acesso a financiamento e segurança jurídica.\n"
                "- **Posseiro (Art. 1.196):** exerce poder de fato (mora ou aluga), mas **sem registro na matrícula** (comum em *contrato de gaveta* ou recibo).\n"
                "- **Risco:** o imóvel segue legalmente em nome do antigo dono (sujeito a penhora por dívidas dele), não financia e sofre deságio na revenda."
            )
        with st.expander("📜 Usucapião: quando a posse vira propriedade", expanded=True):
            st.markdown(
                "A **usucapião** (Arts. 1.238 a 1.244 do Código Civil) permite ao **posseiro** adquirir a **propriedade formal** "
                "e abrir matrícula, cumprindo a **função social da propriedade**.\n\n"
                "- **Requisitos:** posse **mansa, pacífica, contínua** (sem oposição) e com **ânimo de dono** (*animus domini*).\n"
                "- **Modalidades:** *Especial Urbana* (5 anos, até 250 m², moradia e único imóvel), *Ordinária* (10 anos, justo título e boa-fé) e *Extraordinária* (15 anos, ou 10 com moradia/obras).\n"
                "- **Vias:** **judicial** ou **extrajudicial** em cartório (Art. 216-A da Lei de Registros Públicos, com advogado e planta). *Bens públicos não sofrem usucapião.*"
            )

    st.divider()
    st.markdown("### 🤝 Conhecimento Técnico e o Papel do Corretor de Imóveis (CRECI)")
    st.warning(
        "**Atenção:** esta ferramenta apoia a triagem inicial, mas **não substitui o Corretor de Imóveis credenciado (CRECI)**.\n\n"
        "1. **Avaliação Real de Mercado:** evita pagar acima do valor justo por m²;\n"
        "2. **Propriedade x Posse:** confere matrícula, certidões e identifica necessidade de regularização ou usucapião;\n"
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
