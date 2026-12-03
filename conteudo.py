import pandas as pd
import streamlit as st


def render_aba_cartilha():
    st.subheader("📘 Educação Financeira e Planejamento Urbano na Prática")
    st.info(
        "Esta cartilha interativa traduz conceitos técnicos de Engenharia de Custos e Direito Urbanístico "
        "para ajudar famílias e pequenos investidores a tomar decisões seguras antes de comprar um imóvel."
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 💰 1. Educação Financeira Imobiliária")
        with st.expander("📌 Custos Ocultos na Aquisição (O preço real do imóvel)", expanded=True):
            st.markdown(
                "O investimento inicial **não é apenas o valor anunciado**. Some sempre:\n"
                "- **ITBI** (imposto municipal de transmissão), **escritura** e **registro** (~3% a 5% do imóvel);\n"
                "- **Reformas e regularização** (pintura, elétrica, averbação ou Habite-se);\n"
                "- **Custos recorrentes** (IPTU, manutenção e eventual vacância)."
            )
        with st.expander("📈 VPL — Valor Presente Líquido"):
            st.markdown(
                "Traz todos os aluguéis e o valor futuro de revenda para o **dinheiro de hoje**, "
                "descontando a sua **TMA** (Taxa Mínima de Atratividade, ex.: rendimento da renda fixa).\n"
                "- **VPL positivo:** o imóvel gera ganho real acima da TMA (**viável**).\n"
                "- **VPL negativo ou zero:** o retorno não compensa o risco (**renegocie o preço**)."
            )
        with st.expander("📊 TIR — Taxa Interna de Retorno"):
            st.markdown(
                "Mostra qual é a **rentabilidade anual real (%)** do investimento imobiliário.\n"
                "- Regra prática: compare sempre a **TIR** com a **TMA**.\n"
                "- Se **TIR supera a TMA**, o imóvel rende mais do que a alternativa financeira escolhida."
            )
        with st.expander("⏳ Payback Simples x Payback Descontado"):
            st.markdown(
                "Indica em **quantos anos** o dinheiro investido volta para o seu bolso.\n"
                "- **Payback Simples:** soma os retornos sem considerar juros no tempo.\n"
                "- **Payback Descontado:** considera o valor do dinheiro no tempo (mais realista e seguro)."
            )

    with c2:
        st.markdown("### 🏛️ 2. Planejamento Urbano e Regularização")
        with st.expander("🗺️ Plano Diretor e Zoneamento Municipal", expanded=True):
            st.markdown(
                "Previsto no **Estatuto da Cidade (Lei nº 10.257/2001)**, o Plano Diretor organiza o crescimento do município.\n"
                "- O **zoneamento** define onde é permitido construir residências, comércios ou indústrias;\n"
                "- Comprar sem consultar a zona pode impedir a abertura de um negócio ou gerar multas."
            )
        with st.expander("📐 Taxa de Ocupação (TO) e Habite-se"):
            st.markdown(
                "A **Taxa de Ocupação** é o percentual máximo do terreno que a construção pode cobrir no pavimento térreo.\n"
                "- Fórmula: **(Área construída no térreo ÷ Área total do terreno) × 100**.\n"
                "- Construir acima do limite impede o **Habite-se**, bloqueia financiamento bancário e reduz o valor de revenda."
            )
        with st.expander("⚖️ Função Social da Propriedade e Registro de Imóveis"):
            st.markdown(
                "Um imóvel regularizado em cartório cumpre sua **função social**, garante acesso ao crédito "
                "e protege o patrimônio da família contra disputas judiciais.\n"
                "- Regra de ouro do Código Civil: **quem não registra na matrícula não é legalmente proprietário**."
            )

    st.divider()
    st.markdown("### 🤝 Conhecimento Técnico e o Papel Indispensável do Corretor de Imóveis")
    st.warning(
        "**Por que contar com um Corretor de Imóveis credenciado (CRECI) para um bom investimento?**\n\n"
        "Esta ferramenta oferece uma triagem técnica inicial, mas **não substitui a assessoria profissional**. "
        "Um corretor habilitado agrega segurança jurídica e rentabilidade ao negócio porque atua em pontos críticos:\n"
        "1. **Avaliação Técnica de Mercado:** evita que o investidor pague acima do valor real por metro quadrado na região;\n"
        "2. **Diligência Documental (*Due Diligence*):** analisa matrícula atualizada, certidões negativas, cadeia dominial e riscos de penhora ou inventário pendente;\n"
        "3. **Segurança Contratual e Financiamento:** estrutura contratos seguros, orienta a averbação e viabiliza aprovação de crédito imobiliário;\n"
        "4. **Preservação do Valor de Revenda:** garante que o imóvel adquirido tenha liquidez futura e plena conformidade legal."
    )


def render_aba_troca_experiencia():
    st.subheader("🤝 Troca de Experiência e Aprimoramento Prático")
    st.caption(
        "Espaço interativo que conecta o conhecimento acadêmico (Gestão em Negócios Imobiliários) "
        "com investidores, compradores e corretores locais."
    )

    col_q, col_f = st.columns([1.1, 1])

    with col_q:
        st.markdown("#### 🧠 Teste Rápido: Aplique o Conhecimento Técnico")
        st.write("Responda aos 3 cenários práticos para validar a compreensão dos indicadores e da regularização:")

        q1 = st.radio(
            "1) Um imóvel apresentou VPL negativo (-R$ 12.000) com TMA de 10% a.a. O que isso indica?",
            [
                "O negócio é ótimo, pois o imóvel sempre valoriza.",
                "O retorno está abaixo da taxa mínima desejada; deve-se renegociar o preço ou rever custos.",
                "Significa que o imóvel está com IPTU atrasado.",
            ],
            index=None,
            key="quiz_q1",
        )
        if q1:
            if "renegociar" in q1:
                st.success("Correto! VPL negativo indica que o retorno fica abaixo da sua TMA.")
            else:
                st.error("Atenção: VPL negativo mostra inviabilidade financeira frente à TMA escolhida.")

        q2 = st.radio(
            "2) Um vendedor oferece uma casa mais barata apenas com 'contrato de gaveta', sem registro em matrícula. Qual o principal risco?",
            [
                "Nenhum risco, desde que tenha firma reconhecida.",
                "Perda de segurança jurídica, impossibilidade de financiamento bancário e desvalorização na revenda.",
                "Apenas atraso na entrega das chaves.",
            ],
            index=None,
            key="quiz_q2",
        )
        if q2:
            if "segurança jurídica" in q2:
                st.success("Correto! Sem registro na matrícula não há propriedade plena nem acesso a crédito imobiliário.")
            else:
                st.error("Atenção: contrato de gaveta não transfere a propriedade no Registro de Imóveis.")

        q3 = st.radio(
            "3) Por que o auxílio de um corretor de imóveis (CRECI) complementa esta calculadora?",
            [
                "Para validar preço de mercado, checar documentação completa e conduzir negociação segura.",
                "Apenas para abrir a porta do imóvel na visita.",
                "Não há necessidade se a planilha der VPL positivo.",
            ],
            index=None,
            key="quiz_q3",
        )
        if q3:
            if "validar preço" in q3:
                st.success("Correto! A combinação de análise financeira + assessoria técnica de um corretor reduz riscos.")
            else:
                st.error("Atenção: números positivos na planilha não eliminam riscos jurídicos e de precificação.")

    with col_f:
        st.markdown("#### 💬 Registro de Troca de Experiência e Feedback")
        if "registros_troca" not in st.session_state:
            st.session_state.registros_troca = []

        with st.form("form_troca_experiencia", clear_on_submit=True):
            perfil = st.selectbox(
                "Seu perfil",
                ["Pequeno Investidor", "Comprador de 1º Imóvel", "Corretor de Imóveis", "Estudante / Profissional da Área"],
            )
            cidade = st.text_input("Cidade / Bairro", value="Carpina - PE")
            tema = st.selectbox(
                "Tema de maior utilidade ou dúvida",
                ["Cálculo de VPL, TIR e Payback", "Plano Diretor e Taxa de Ocupação", "Regularização e Matrícula", "Assessoria de Corretor e Financiamento"],
            )
            nota = st.slider("Clareza didática da ferramenta (1 a 5)", 1, 5, 5)
            relato = st.text_area("Compartilhe sua experiência, caso prático ou sugestão de melhoria:", height=90)
            enviado = st.form_submit_button("Registrar Interação", use_container_width=True)

            if enviado:
                st.session_state.registros_troca.append({
                    "Perfil": perfil,
                    "Local": cidade,
                    "Tema": tema,
                    "Nota": nota,
                    "Relato / Sugestão": relato.strip() or "Ferramenta testada e validada na simulação.",
                })
                st.success("Interação registrada! Obrigado por contribuir para o aprimoramento do projeto.")

        if st.session_state.registros_troca:
            df_reg = pd.DataFrame(st.session_state.registros_troca)
            st.dataframe(df_reg, use_container_width=True, hide_index=True)
            st.download_button(
                "📥 Exportar Registros de Troca de Experiência (.csv)",
                df_reg.to_csv(index=False).encode("utf-8-sig"),
                "Registros_Troca_Experiencia.csv",
                "text/csv",
                use_container_width=True,
            )
        else:
            st.info("Preencha o formulário acima durante testes ou orientações para registrar a troca de experiência e exportar o comprovante em CSV.")
