import streamlit as st
import pandas as pd

st.title("Dashboard de Vendas Simplificado")

dados = {
    "Produto": ["Teclado Mecânico", 
                "Mouse Wireless", 
                "Monitor Ultrawide", 
                "Cadeira Ergonômica"],
    "Quantidade Vendida": [45, 80, 15, 23],
    "Faturamento (R$)": [11250, 14400, 21750, 25300]
}
df = pd.DataFrame(dados)

st.sidebar.header("Filtros do Sistema")

# 1. Filtro de Produto
lista_produtos = ["Todos"] + list(df["Produto"])
produto_selecionado = st.sidebar.selectbox("Escolha um produto:", lista_produtos)

# 2. Filtro de Faturamento Mínimo
faturamento_minimo = st.sidebar.slider(
    "Faturamento Mínimo (R$):", 
    min_value=0, 
    max_value=30000, 
    value=0, 
    step=1000
)

# 3. NOVO FILTRO: Filtro de Quantidade Mínima
quantidade_minima = st.sidebar.slider(
    "Quantidade Mínima Vendida:", 
    min_value=0, 
    max_value=100, 
    value=0, # Começa em 0 para mostrar tudo inicialmente
    step=5
)

# Aplicando a lógica dos três filtros combinados
if produto_selecionado == "Todos":
    # Filtra por Faturamento E por Quantidade
    dados_filtrados = df[
        (df["Faturamento (R$)"] >= faturamento_minimo) & 
        (df["Quantidade Vendida"] >= quantidade_minima)
    ]
else:
    # Filtra por Produto E por Faturamento E por Quantidade
    dados_filtrados = df[
        (df["Produto"] == produto_selecionado) & 
        (df["Faturamento (R$)"] >= faturamento_minimo) & 
        (df["Quantidade Vendida"] >= quantidade_minima)
    ]

# Lógica para exibir os Cards Superiores
if dados_filtrados.empty:
    st.warning("Nenhum produto atende a essa combinação de filtros. Tente ajustar os valores da lateral.")
elif produto_selecionado != "Todos":
    st.write(f"### Detalhes de: {produto_selecionado}")
    col1, col2 = st.columns(2)
    col1.metric("Qtd Vendida", int(dados_filtrados["Quantidade Vendida"].iloc[0]))
    col2.metric("Faturamento", f"R$ {dados_filtrados['Faturamento (R$)'].iloc[0]:,}")

# Exibindo a Tabela Geral Filtrada e o Gráfico
st.write("### Tabela de Produtos Filtrados")
st.dataframe(dados_filtrados, use_container_width=True)

st.write("### Gráfico de Faturamento")
st.bar_chart(data=dados_filtrados, x="Produto", y="Faturamento (R$)")