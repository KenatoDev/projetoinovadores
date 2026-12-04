import pandas as pd
import streamlit as st


def render_aba_cartilha():
    st.subheader("Educação financeira e conhecimento imobiliário")
    st.caption("Conceitos essenciais para avaliar custos, retorno, documentação e uso do imóvel.")
    st.info(
        "Esta cartilha interativa reúne conceitos de Engenharia de Custos, Direito Imobiliário "
        "e Planejamento Urbano para apoiar a análise inicial de famílias e pequenos investidores."
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 💰 Educação financeira imobiliária")
        with st.expander("Custos ocultos na aquisição", expanded=True):
            st.markdown(
                "O investimento inicial não se limita ao preço anunciado. Considere:\n\n"
                "- **ITBI, escritura e registro:** os percentuais variam conforme município, operação e tabela aplicável;\n"
                "- **Reformas e regularização:** reparos, averbação e documentos eventualmente necessários;\n"
                "- **Custos recorrentes:** IPTU, manutenção, condomínio e períodos sem locação."
            )
        with st.expander("VPL — Valor Presente Líquido", expanded=True):
            st.markdown(
                "Traz os fluxos futuros para o valor de hoje, descontando a Taxa Mínima de Atratividade (TMA).\n\n"
                "- **VPL positivo:** os fluxos projetados superam a remuneração exigida pela TMA;\n"
                "- **VPL igual a zero:** os fluxos equivalem à TMA utilizada;\n"
                "- **VPL negativo:** os fluxos não alcançam a TMA nas premissas informadas."
            )
        with st.expander("TIR — Taxa Interna de Retorno"):
            st.markdown(
                "É a taxa que torna o VPL dos fluxos igual a zero. Compare a TIR com a TMA, "
                "observando as limitações do fluxo projetado e a possibilidade de resultados múltiplos."
            )
        with st.expander("Payback simples e descontado"):
            st.markdown(
                "- **Simples:** estima quando os fluxos acumulados recuperam o investimento, sem desconto.\n"
                "- **Descontado:** considera o valor do dinheiro no tempo por meio da TMA.\n\n"
                "O payback não mede sozinho a rentabilidade total do investimento."
            )

    with c2:
        st.markdown("### ⚖️ Direito imobiliário e planejamento urbano")
        with st.expander("Plano Diretor, zoneamento e taxa de ocupação", expanded=True):
            st.markdown(
                "O Plano Diretor e a legislação municipal orientam o uso e a ocupação do solo.\n\n"
                "- **Zoneamento:** define usos e parâmetros aplicáveis a cada área;\n"
                "- **Taxa de Ocupação (TO):** área de projeção da edificação no terreno ÷ área do terreno × 100;\n"
                "- **Atenção:** limites e exigências devem ser confirmados na legislação municipal vigente."
            )
        with st.expander("Propriedade e posse — Código Civil", expanded=True):
            st.markdown(
                "O art. 1.245 do Código Civil estabelece que a propriedade imobiliária entre vivos "
                "se transfere com o registro do título no Cartório de Registro de Imóveis.\n\n"
                "- **Propriedade:** direito real formalizado no registro imobiliário;\n"
                "- **Posse:** exercício de fato de poderes inerentes à propriedade;\n"
                "- **Risco:** contratos particulares e recibos, isoladamente, não substituem o registro "
                "necessário à transferência da propriedade."
            )
        with st.expander("Usucapião: aquisição da propriedade pela posse"):
            st.markdown(
                "A usucapião possui modalidades e requisitos próprios previstos na Constituição, no Código Civil "
                "e na legislação registral.\n\n"
                "- Exige análise da modalidade, prazo, natureza e características da posse;\n"
                "- Pode ocorrer pela via judicial ou extrajudicial, conforme os requisitos legais;\n"
                "- Bens públicos não podem ser adquiridos por usucapião.\n\n"
                "A análise de um caso concreto exige orientação jurídica especializada."
            )

    st.divider()
    st.markdown("### 🤝 Conhecimento técnico e papel do corretor de imóveis")
    st.warning(
        "**Importante:** a ferramenta apoia uma triagem inicial e não substitui o trabalho de "
        "profissionais habilitados.\n\n"
        "1. **Avaliação de mercado:** pesquisa de imóveis comparáveis e análise do preço por m²;\n"
        "2. **Conferência documental:** identificação de documentos e possíveis necessidades de regularização;\n"
        "3. **Negociação e orientação:** apoio à compreensão da operação e encaminhamento aos profissionais competentes."
    )


def render_aba_troca_experiencia():
    st.subheader("Troca de experiência e aprimoramento prático")
    st.caption("Um espaço acadêmico para testar conceitos, registrar percepções e identificar melhorias.")

    col_q, col_f = st.columns([1.05, 1])

    with col_q:
        st.markdown("### 🧠 Teste rápido")
        st.write("Aplique o conhecimento apresentado na cartilha.")

        q1 = st.radio(
            "1. Um imóvel apresenta VPL negativo à TMA escolhida. Isso indica que:",
            [
                "O negócio é ótimo porque imóveis sempre valorizam.",
                "Os fluxos projetados não alcançam a TMA; é necessário rever preço, custos ou premissas.",
                "O imóvel está necessariamente com IPTU atrasado.",
            ],
            index=None, key="quiz_q1",
        )
        if q1:
            if "não alcançam" in q1:
                st.success("Correto! O VPL negativo indica que os fluxos não atingem a TMA nas premissas utilizadas.")
            else:
                st.error("Revise o conceito de VPL: ele avalia os fluxos projetados em relação à TMA.")

        q2 = st.radio(
            "2. O que transfere a propriedade imobiliária entre vivos?",
            [
                "Apenas um recibo particular.",
                "O registro do título no Cartório de Registro de Imóveis.",
                "A entrega das chaves, em qualquer situação.",
            ],
            index=None, key="quiz_q2",
        )
        if q2:
            if "registro do título" in q2:
                st.success("Correto! Essa é a regra geral prevista no art. 1.245 do Código Civil.")
            else:
                st.error("A regra geral do art. 1.245 exige o registro do título.")

        q3 = st.radio(
            "3. Por que a análise financeira não substitui a conferência documental?",
            [
                "Porque VPL positivo não comprova a regularidade jurídica ou urbanística.",
                "Porque documentos não influenciam uma negociação.",
                "Porque o corretor pode dispensar qualquer consulta documental.",
            ],
            index=None, key="quiz_q3",
        )
        if q3:
            if "não comprova" in q3:
                st.success("Correto! São dimensões diferentes e complementares da análise.")
            else:
                st.error("Uma análise financeira favorável não comprova a situação documental do imóvel.")

    with col_f:
        st.markdown("### 💬 Registro de experiência")
        st.write("Registre uma percepção sobre a ferramenta ou sobre o conteúdo.")
        if "registros_troca" not in st.session_state:
            st.session_state.registros_troca = []

        with st.form("form_troca_experiencia", clear_on_submit=True):
            perfil = st.selectbox(
                "Seu perfil",
                ["Pequeno investidor", "Comprador de 1º imóvel", "Corretor de imóveis", "Estudante / Área"],
            )
            cidade = st.text_input("Cidade / Bairro", value="Carpina - PE")
            tema = st.selectbox(
                "Tema de maior utilidade ou dúvida",
                [
                    "VPL, TIR e Payback",
                    "Plano Diretor e Taxa de Ocupação",
                    "Propriedade, posse e usucapião",
                    "Documentação e negociação imobiliária",
                ],
            )
            nota = st.slider("Clareza do conteúdo (1 a 5)", 1, 5, 5)
            relato = st.text_area(
                "Experiência prática ou sugestão de melhoria",
                height=110,
                placeholder="Conte brevemente sua experiência ou sugestão...",
            )
            enviar = st.form_submit_button("Registrar experiência", use_container_width=True)

            if enviar:
                st.session_state.registros_troca.append({
                    "Perfil": perfil,
                    "Local": cidade.strip() or "Não informado",
                    "Tema": tema,
                    "Nota": nota,
                    "Relato": relato.strip() or "Sem relato adicional.",
                })
                st.success("Experiência registrada nesta sessão!")

        if st.session_state.registros_troca:
            df_reg = pd.DataFrame(st.session_state.registros_troca)
            st.markdown("#### Registros desta sessão")
            st.dataframe(df_reg, use_container_width=True, hide_index=True)
            st.download_button(
                "📥 Exportar registros (.csv)",
                df_reg.to_csv(index=False).encode("utf-8-sig"),
                "Registros_Troca_Experiencia.csv",
                "text/csv",
                use_container_width=True,
            )
        else:
            st.info("Os registros aparecerão aqui após o envio do formulário.")

    st.caption(
        "Observação: os registros são mantidos apenas na sessão atual da aplicação. "
        "Eles não formam um banco de dados permanente."
    )
