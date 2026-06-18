import streamlit as st

st.set_page_config(page_title="App ETEC Urupes", 
                   layout="wide")

st.title("Primeiro App com Streamlit")

st.subheader("Bem-vindo ao curso de Desenvolvimento de Sistemas de :blue[Urupes]")

nome_aluno = st.text_input("Digite seu nome:")

if st.button("Confirmar"):
    if nome_aluno.strip():
        st.success(f"Ola, {nome_aluno}! Seu primeiro app web esta funcionando!")
    else:
        st.error("Por favor, digite seu nome Valido.")
