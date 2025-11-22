import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------------------------
# CONFIGURAÇÃO DO DASHBOARD
# ------------------------------------------
st.set_page_config(
    page_title="BioFleet AI – Monitoramento Marítimo",
    layout="wide"
)

st.title("🌊 BioFleet AI – Dashboard Interativo")
st.markdown("Monitoramento inteligente da frota usando IA.")

# ------------------------------------------
# UPLOAD DO ARQUIVO
# ------------------------------------------
st.sidebar.header("📁 Carregar Dados")
file = st.sidebar.file_uploader("Envie o arquivo CSV", type=["csv"])

if file:
    df = pd.read_csv(file)

    st.success("Arquivo carregado com sucesso!")
    st.write("### Prévia dos dados")
    st.dataframe(df.head())

    # ------------------------------------------
    # FILTROS
    # ------------------------------------------
    navios = df["Navio"].unique().tolist()
    navio_sel = st.sidebar.multiselect("Filtrar por Navio", navios, default=navios)

    df_filtrado = df[df["Navio"].isin(navio_sel)]

    # ------------------------------------------
    # MÉTRICAS
    # ------------------------------------------
    st.write("### 📌 Indicadores Gerais")
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Qtd. Registros", len(df_filtrado))
    col2.metric("Temperatura Média", round(df_filtrado["Temperatura"].mean(), 2))
    col3.metric("Pressão Média", round(df_filtrado["Pressão"].mean(), 2))
    col4.metric("Consumo Médio", round(df_filtrado["Consumo"].mean(), 2))

    # ------------------------------------------
    # GRÁFICOS
    # ------------------------------------------
    st.write("### 📊 Gráficos Interativos")

    fig1 = px.line(df_filtrado, x="Data", y="Consumo", color="Navio",
                   title="Consumo ao Longo do Tempo")
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.scatter(df_filtrado, x="Temperatura", y="Consumo",
                      color="Navio", title="Temperatura vs Consumo")
    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.box(df_filtrado, x="Navio", y="Consumo",
                  title="Distribuição do Consumo por Navio")
    st.plotly_chart(fig3, use_container_width=True)

    # ------------------------------------------
    # PREVISÃO (placeholder – conecto o modelo se quiser)
    # ------------------------------------------
    st.write("### 🤖 Previsão de Consumo (Protótipo)")
    st.info("Aqui futuramente ficará o modelo de previsão!")
else:
    st.warning("Envie um arquivo CSV para iniciar o dashboard.")
