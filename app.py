import streamlit as st
import pandas as pd
import plotly.express as px

if "registros" not in st.session_state:
    st.session_state.registros = []

# Configuração da página
st.set_page_config(
    page_title="AgroAssist",
    page_icon="🌱",
    layout="wide"
)

# Título principal
st.title("🌱 AgroAssist")

st.write("""
Sistema de Apoio ao Monitoramento Agrícola
""")

st.divider()

# Menu lateral
#pensei bastante e acho que fica mais rapido de ver já que as pessoas
#leem da esquerda para a direita e talvez seja uma boa interface para usar no celular
#seria uma boa desenvolver para celular
pagina = st.sidebar.radio(
    "Escolha uma opção:",
    [
        "🏠 Início",
        "🐛 Monitoramento de Pragas",
        "💧 Recomendação de Irrigação",
        "📊 Dashboard"
    ]
)

# Página Inicial
if pagina == "🏠 Início":

    st.header("Bem-vindo ao AgroAssist")

    st.info("""
    Este sistema auxilia produtores rurais no monitoramento de pragas
    e na tomada de decisões sobre irrigação.
    """)

##################################################################################
#Já queria começar a trabalhar em uns exercicios para um futuro projeto então vamos ver no que
#
# Página de Pragas
elif pagina == "🐛 Monitoramento de Pragas":

    st.header("🐛 Monitoramento de Pragas")

    propriedade = st.text_input("Nome da propriedade")

    cultura = st.selectbox(
        "Cultura",
        [
            "Soja",
            "Jambo",
            "Mandioca",
            "Feijão",
            "Açaí"
        ]
    )

    praga = st.selectbox(
        "Praga identificada",
        [
            "Lagarta",
            "Pulgão",
            "Mosca-branca",
            "Percevejo",
            "Mosca das frutas"
        ]
    )

    infestacao = st.number_input(
        "Nível de infestação (%)",
        min_value=0,
        max_value=100,
        value=10
    )

    if st.button("Registrar ocorrência"):

        if infestacao < 30:
            risco = "Baixo"

        elif infestacao < 70:
            risco = "Médio"

        else:
            risco = "Alto"

        registro = {
            "Propriedade": propriedade,
            "Cultura": cultura,
            "Praga": praga,
            "Infestação": infestacao,
            "Risco": risco
        }

        st.session_state.registros.append(registro)

        st.success("Registro salvo com sucesso!")

        st.write(f"Classificação de risco: **{risco}**")


###########################################################################
# Página de Irrigação
elif pagina == "💧 Recomendação de Irrigação":

    st.header("💧 Recomendação de Irrigação")

    temperatura = st.number_input(
        "Temperatura (°C)",
        min_value=0,
        max_value=50,
        value=25
    )

    umidade = st.number_input(
        "Umidade do Ar (%)",
        min_value=0,
        max_value=100,
        value=60
    )

    solo = st.selectbox(
        "Tipo de Solo",
        [
            "Argiloso",
            "Arenoso",
            "Misto"
        ]
    )

    if st.button("Calcular Irrigação"):

        if temperatura > 32 and umidade < 50:
            recomendacao = "Alta Irrigação"

        elif temperatura > 25:
            recomendacao = "Irrigação Moderada"

        else:
            recomendacao = "Baixa Irrigação"

        # Ajuste pelo tipo de solo
        if solo == "Arenoso":
            observacao = "⚠️ Solo arenoso perde água rapidamente."

        elif solo == "Argiloso":
            observacao = "ℹ️ Solo argiloso retém água por mais tempo."

        else:
            observacao = "✅ Solo com retenção intermediária."

        st.success(f"Recomendação: {recomendacao}")

        st.info(observacao)

        # Índice Agrícola simples
        indice = (temperatura * 0.6) + ((100 - umidade) * 0.4)

        st.metric(
            "Índice de Necessidade Hídrica",
            round(indice, 1)
        )
        ###########################################################################
# Dashboard
elif pagina == "📊 Dashboard":

    st.header("📊 Dashboard Agrícola")

    if len(st.session_state.registros) == 0:

        st.warning("Nenhum registro cadastrado ainda.")

    else:

        df = pd.DataFrame(st.session_state.registros)

        st.subheader("Histórico de Registros")

        st.dataframe(df, use_container_width=True)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total de Registros",
                len(df)
            )

        with col2:
            st.metric(
                "Culturas Monitoradas",
                df["Cultura"].nunique()
            )

        st.divider()

        st.subheader("Distribuição de Pragas")

        grafico_pragas = px.histogram(
            df,
            x="Praga"
        )

        st.plotly_chart(
            grafico_pragas,
            use_container_width=True
        )

        st.subheader("Distribuição dos Riscos")

        grafico_risco = px.histogram(
            df,
            x="Risco"
        )

        st.plotly_chart(
            grafico_risco,
            use_container_width=True
        )