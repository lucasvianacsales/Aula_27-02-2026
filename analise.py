import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("vendas_5000_linhas_tratado.csv")

st.set_page_config(page_title="Dashboard Vendas", page_icon="🚀", layout="wide")

st.sidebar.header("Filtros")

categorias = ["Todos"] + df["categoria"].unique().tolist()

filtro_categoria = st.sidebar.selectbox("Escolha uma categoria:", categorias)

filtro_regiao = st.sidebar.selectbox("Escolha uma região", options=["Todos"] + df["regiao"].unique().tolist())

formas_de_pagamento = df["forma_pagamento"].unique()

filtro_pagamento = st.sidebar.multiselect("Escolha uma forma de pagamento", options=df["forma_pagamento"].unique(), default=df["forma_pagamento"].unique())



if filtro_categoria != "Todos":
    df = df[df["categoria"] == filtro_categoria]

if filtro_regiao != "Todos":
    df = df[df["regiao"] == filtro_regiao]

if filtro_pagamento == []:
    filtro_pagamento = df["forma_pagamento"].unique()

df = df[df["forma_pagamento"].isin(filtro_pagamento)]

st.title("Dashboard Vendas")
st.header("2026")


faturamento_bruto_total = df["total_venda"].round(2).sum()

lucro_total = df["lucro_venda"].sum()

margem_lucro = (lucro_total/faturamento_bruto_total)*100


col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Faturamento Bruto", f"R$ {faturamento_bruto_total:,.2f}")

with col2:
    st.metric("Lucro Total", f"R$ {lucro_total:,.2f} reais")

with col3:
    st.metric("Margem de Lucro", f"{margem_lucro:.2f}%")

faturamento_por_categoria_df = df.groupby("categoria").agg(
    faturamento_total = ("total_venda", "sum")
).reset_index()

faturamento_por_regiao_df = df.groupby("regiao").agg(
    faturamento_total = ("total_venda", "sum")
).reset_index()

ranking_clientes_df = (
    df.groupby("cliente")
    .agg(
        faturamento_total=("total_venda", "sum"),
        qtd_compras=("total_venda", "count")
    )
    .reset_index()
    .sort_values(by="faturamento_total", ascending=False)
)

ranking_clientes_df["Ranking"] = range(1, len(ranking_clientes_df) + 1)

aba1, aba2, aba3, aba4 = st.tabs(["Dados", "Categoria", "Região", "Ranking"])

with aba1:
    st.dataframe(df)

with aba2:
    st.subheader("Faturamento por Categoria")
    st.dataframe(faturamento_por_categoria_df)

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(faturamento_por_categoria_df["categoria"], faturamento_por_categoria_df["faturamento_total"])
    ax.set_title("Faturamento por Categoria")
    ax.set_xlabel("Categorias")
    ax.set_ylabel("Faturamento")
    ax.grid(True, axis="y")

    fig.tight_layout()

    st.pyplot(fig)

with aba3:
    st.subheader("Faturamento por Região")
    st.dataframe(faturamento_por_regiao_df)

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(faturamento_por_regiao_df["regiao"], faturamento_por_regiao_df["faturamento_total"])
    ax.set_title("Faturamento por Região")
    ax.set_xlabel("Regiões")
    ax.set_ylabel("Faturamento")
    ax.grid(True)

    fig.tight_layout()

    st.pyplot(fig)

with aba4:
    st.subheader("Top 10 Clientes")
    st.dataframe(
        ranking_clientes_df.head(10),
        use_container_width=True
    )