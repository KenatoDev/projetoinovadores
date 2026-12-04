
import pandas as pd
import streamlit as st


# =========================================================
# ABA 1 — CARTILHA EDUCATIVA
# =========================================================

def render_aba_cartilha():
    st.subheader("Educação financeira e conhecimento imobiliário")
    st.caption(
        "Entenda os principais conceitos antes de tomar decisões "
        "sobre compra, venda ou investimento em imóveis."
    )

    st.info(
        "Esta cartilha reúne conceitos de educação financeira, "
        "Direito Imobiliário e Planejamento Urbano para apoiar "
        "a compreensão inicial de uma operação imobiliária."
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### 💰 Educação financeira imobiliária")

        with st.expander("Custos envolvidos na aquisição", expanded=True):
            st.markdown("""
            O preço anunciado não representa necessariamente o custo total
            para adquirir um imóvel.

            **Considere também:**

            - **ITBI:** imposto municipal incidente sobre a transmissão
              de imóveis, conforme a legislação aplicável.
            - **Escritura e registro:** despesas que podem variar conforme
              a operação e as tabelas de emolumentos.
            - **Reformas e regularização:** reparos, adequações e
              providências documentais eventualmente necessárias.
            - **Custos recorrentes:** IPTU, condomínio, manutenção,
              seguros e períodos sem locação.

            **Dica:** solicite estimativas dos custos antes de fechar
            a negociação.
            """)

        with st.expander("VPL — Valor Presente Líquido", expanded=True):
            st.markdown("""
            O VPL compara o investimento inicial com o valor presente
            dos fluxos financeiros futuros, descontados pela
            Taxa Mínima de Atratividade (TMA).

            **Interpretação:**

            - **VPL positivo:** os fluxos projetados superam a remuneração
              exigida pela TMA.
            - **VPL igual a zero:** os fluxos equivalem à TMA utilizada.
            - **VPL negativo:** os fluxos não alcançam a TMA nas
              premissas informadas.

            O resultado depende da qualidade das estimativas utilizadas.
            """)

        with st.expander("TIR — Taxa Interna de Retorno"):
            st.markdown("""
            A TIR é a taxa que torna o VPL dos fluxos financeiros igual
            a zero.

            Ela pode ser comparada à TMA:

            - **TIR superior à TMA:** indica retorno projetado acima
              da taxa mínima exigida.
            - **TIR igual à TMA:** indica equivalência entre as taxas.
            - **TIR inferior à TMA:** indica retorno projetado abaixo
              da taxa mínima exigida.

            A TIR deve ser interpretada junto com o VPL. Dependendo
            dos fluxos, pode não existir uma solução única ou
            matematicamente determinável.
            """)

        with st.expander("Payback simples e descontado"):
            st.markdown("""
            O Payback estima o tempo necessário para recuperar
            o investimento inicial.

            - **Simples:** considera os valores dos fluxos sem desconto.
            - **Descontado:** considera o valor do dinheiro ao longo
              do tempo, utilizando a TMA.

            O Payback não mede sozinho a rentabilidade total do negócio.
            Um investimento pode recuperar o capital rapidamente e,
            ainda assim, apresentar retorno total pouco atrativo.
            """)

        with st.expander("Renda de aluguel e custos operacionais"):
            st.markdown("""
            O aluguel recebido não representa necessariamente o lucro
            obtido com o imóvel.

            É importante considerar:

            - Manutenção e reparos;
            - Condomínio e IPTU, conforme a responsabilidade contratual;
            - Vacância e inadimplência;
            - Seguros, administração e tributos;
            - Despesas extraordinárias.

            Uma estimativa de renda líquida mais realista ajuda a evitar
            expectativas excessivamente otimistas.
            """)

    with c2:
        st.markdown("### ⚖️ Direito imobiliário e planejamento urbano")

        with st.expander("Plano Diretor, zoneamento e taxa de ocupação", expanded=True):
            st.markdown("""
            O Plano Diretor e as normas municipais orientam o
            desenvolvimento urbano e o uso dos imóveis.

            **Conceitos importantes:**

            - **Zoneamento:** estabelece usos e parâmetros urbanísticos
              para diferentes áreas do município.
            - **Taxa de Ocupação (TO):** relação entre a projeção
              horizontal da edificação e a área do terreno.
            - **Recuos:** afastamentos exigidos entre a construção
              e os limites do terreno.

            **Fórmula da taxa de ocupação:**

            TO = (área de projeção da edificação ÷ área do terreno) × 100

            Os limites e as exigências devem ser confirmados na
            legislação municipal vigente e para o lote específico.
            """)

        with st.expander("Propriedade e posse — Código Civil"):
            st.markdown("""
            O artigo 1.245 do Código Civil estabelece que a propriedade
            imobiliária entre vivos se transfere mediante o registro
            do título translativo no Cartório de Registro de Imóveis.

            **Entenda a diferença:**

            - **Propriedade:** direito real sobre o imóvel, observadas
              as regras legais e registrais.
            - **Posse:** exercício de fato de poderes relacionados
              ao uso ou à disposição do bem.

            Um contrato particular ou recibo, isoladamente, não substitui
            o registro necessário à transferência da propriedade.

            A situação concreta deve ser examinada com base nos
            documentos e registros pertinentes.
            """)

        with st.expander("Usucapião: aquisição da propriedade pela posse"):
            st.markdown("""
            A usucapião é uma forma de aquisição da propriedade
            condicionada ao cumprimento de requisitos legais.

            Existem diferentes modalidades, com exigências próprias
            relacionadas, entre outros aspectos, ao prazo, à natureza
            da posse e às características do imóvel.

            - Pode ocorrer pela via judicial ou extrajudicial,
              conforme os requisitos aplicáveis.
            - A documentação e a situação da posse precisam ser analisadas.
            - Bens públicos não podem ser adquiridos por usucapião.

            **Importante:** a análise de um caso concreto exige
            orientação jurídica especializada.
            """)

        with st.expander("Documentos importantes na compra de um imóvel"):
            st.markdown("""
            A documentação deve ser examinada de acordo com o tipo
            de imóvel e as características da negociação.

            Alguns documentos que podem ser relevantes:

            - Matrícula atualizada do imóvel;
            - Certidão de ônus e informações registrais;
            - Comprovantes e informações sobre IPTU;
            - Documentação de construção e Habite-se, quando aplicável;
            - Certidões e documentos relacionados aos vendedores;
            - Informações sobre condomínio, quando houver.

            A lista não é exaustiva. A documentação necessária deve
            ser definida conforme o caso concreto.
            """)

    st.divider()

    st.markdown("### 🤝 Conhecimento técnico e responsabilidade profissional")

    st.warning(
        "**A ferramenta oferece apoio informativo e uma triagem preliminar.** "
        "Ela não certifica a situação de um imóvel e não substitui "
        "a atuação de profissionais habilitados."
    )

    p1, p2 = st.columns(2)

    with p1:
        st.markdown("""
        **Quando procurar um profissional:**

        - **Corretor de imóveis habilitado:** avaliação de mercado,
          intermediação e orientação na negociação.
        - **Advogado:** análise jurídica, contratos, propriedade,
          posse e questões registrais.
        """)

    with p2:
        st.markdown("""
        **Outras análises importantes:**

        - **Engenheiro ou arquiteto:** condições construtivas,
          projetos e aspectos técnicos ou urbanísticos.
        - **Prefeitura e cartório:** confirmação de informações
          oficiais, registros e parâmetros municipais.
        """)

    st.markdown("""
    <div class="professional">
        <strong>Responsável pelo desenvolvimento e análise preliminar</strong><br>
        Paulo Kenato Gomes Francisco Carvalho<br>
        Projeto acadêmico — Laboratório de Projetos Inovadores.
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# ABA 4 — TROCA DE EXPERIÊNCIAS
# =========================================================

def render_aba_troca_experiencia():
    st.subheader("Troca de experiências e aprimoramento prático")
    st.caption(
        "Teste seus conhecimentos e registre sugestões para "
        "o aprimoramento da ferramenta."
    )

    col_q, col_f = st.columns([1.05, 1])

    # -----------------------------------------------------
    # QUIZ
    # -----------------------------------------------------

    with col_q:
        st.markdown("### 🧠 Teste seus conhecimentos")
        st.write("Responda às perguntas com base nos conceitos da cartilha.")

        perguntas = [
            {
                "pergunta": (
                    "1. Um imóvel apresenta VPL negativo à TMA escolhida. "
                    "O que isso indica?"
                ),
                "opcoes": [
                    "O negócio é ótimo porque imóveis sempre valorizam.",
                    "Os fluxos projetados não alcançam a TMA; "
                    "é necessário rever preço, custos ou premissas.",
                    "O imóvel está necessariamente com IPTU atrasado.",
                ],
                "correta": 1,
                "explicacao": (
                    "O VPL negativo indica que os fluxos projetados "
                    "não atingem a remuneração mínima exigida pela TMA."
                ),
            },
            {
                "pergunta": (
                    "2. O que transfere a propriedade imobiliária "
                    "entre vivos, conforme a regra geral?"
                ),
                "opcoes": [
                    "Apenas um recibo particular.",
                    "O registro do título no Cartório de Registro de Imóveis.",
                    "A entrega das chaves em qualquer situação.",
                ],
                "correta": 1,
                "explicacao": (
                    "O artigo 1.245 do Código Civil estabelece o registro "
                    "do título translativo como requisito para a "
                    "transferência da propriedade entre vivos."
                ),
            },
            {
                "pergunta": (
                    "3. Por que uma análise financeira favorável "
                    "não substitui a conferência documental?"
                ),
                "opcoes": [
                    "Porque VPL positivo não comprova a regularidade "
                    "jurídica ou urbanística.",
                    "Porque documentos não influenciam uma negociação.",
                    "Porque o corretor pode dispensar qualquer "
                    "consulta documental.",
                ],
                "correta": 0,
                "explicacao": (
                    "A análise financeira e a conferência documental "
                    "são dimensões diferentes e complementares."
                ),
            },
        ]

        acertos = 0
        respondidas = 0

        for i, pergunta in enumerate(perguntas):
            resposta = st.radio(
                pergunta["pergunta"],
                pergunta["opcoes"],
                index=None,
                key=f"quiz_q{i + 1}",
            )

            if resposta is not None:
                respondidas += 1
                indice = pergunta["opcoes"].index(resposta)

                if indice == pergunta["correta"]:
                    acertos += 1
                    st.success(f"Correto! {pergunta['explicacao']}")
                else:
                    st.error(f"Resposta incorreta. {pergunta['explicacao']}")

        if respondidas == len(perguntas):
            st.metric("Resultado do teste", f"{acertos}/3 acertos")

            if acertos == 3:
                st.success("Excelente! Você acertou todas as questões.")
            elif acertos == 2:
                st.info("Bom resultado! Revise os conceitos da questão incorreta.")
            else:
                st.info("Vale a pena revisar a cartilha e tentar novamente.")

        else:
            st.caption(
                f"Perguntas respondidas: {respondidas} de {len(perguntas)}."
            )

    # -----------------------------------------------------
    # FORMULÁRIO DE EXPERIÊNCIA
    # -----------------------------------------------------

    with col_f:
        st.markdown("### 💬 Compartilhe sua experiência")
        st.write(
            "Conte o que achou da ferramenta ou indique "
            "um ponto que poderia ser melhorado."
        )

        if "registros_troca" not in st.session_state:
            st.session_state.registros_troca = []

        with st.form("form_troca_experiencia", clear_on_submit=True):
            perfil = st.selectbox(
                "Seu perfil",
                [
                    "Pequeno investidor",
                    "Comprador de primeiro imóvel",
                    "Corretor de imóveis",
                    "Estudante / Área imobiliária",
                    "Outro",
                    "Prefiro não informar",
                ],
            )

            cidade = st.text_input(
                "Cidade / Bairro (opcional)",
                placeholder="Se desejar, informe sua localização.",
            )

            tema = st.selectbox(
                "Tema de maior utilidade ou dúvida",
                [
                    "VPL, TIR e Payback",
                    "Plano Diretor e Taxa de Ocupação",
                    "Propriedade, posse e usucapião",
                    "Documentação imobiliária",
                    "Custos de aquisição e negociação",
                    "Usabilidade da plataforma",
                ],
            )

            nota = st.slider(
                "Clareza do conteúdo (1 a 5)",
                min_value=1,
                max_value=5,
                value=5,
            )

            relato = st.text_area(
                "Experiência prática ou sugestão de melhoria",
                height=110,
                placeholder="Escreva sua opinião ou sugestão...",
            )

            enviar = st.form_submit_button(
                "Registrar experiência",
                use_container_width=True,
            )

            if enviar:
                st.session_state.registros_troca.append({
                    "Perfil": perfil,
                    "Local": cidade.strip() or "Não informado",
                    "Tema": tema,
                    "Nota": nota,
                    "Relato": relato.strip() or "Sem relato adicional.",
                })

                st.success("Experiência registrada nesta sessão!")

        # -------------------------------------------------
        # REGISTROS DA SESSÃO
        # -------------------------------------------------

        if st.session_state.registros_troca:
            df_reg = pd.DataFrame(st.session_state.registros_troca)

            st.markdown("#### Registros desta sessão")

            st.dataframe(
                df_reg,
                use_container_width=True,
                hide_index=True,
            )

            st.download_button(
                "📥 Exportar registros (.csv)",
                data=df_reg.to_csv(index=False).encode("utf-8-sig"),
                file_name="Registros_Troca_Experiencia.csv",
                mime="text/csv",
                use_container_width=True,
            )
        else:
            st.info(
                "Os registros aparecerão aqui depois do envio do formulário."
            )

    st.caption(
        "Privacidade: os registros são mantidos apenas na sessão atual "
        "da aplicação. Não são enviados para um banco de dados permanente. "
        "Evite inserir dados pessoais, documentos ou informações sigilosas."
    )
    
