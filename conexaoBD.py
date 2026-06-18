import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(layout="wide")

st.title("Sistema de Alunos - Conexão com Banco de Dados")

NOME_BANCO = "escola_tecnica.db"

conn_inicial = sqlite3.connect(NOME_BANCO,
                                  check_same_thread=False)
cursor_inicial = conn_inicial.cursor()

cursor_inicial.execute("""
CREATE TABLE IF NOT EXISTS tb_alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    curso TEXT 
 )
""")

st.subheader("Cadastrar Aluno")

col_nome, col_curso = st.columns(2)

with col_nome:
    nome_aluno = st.text_input("Nome do Aluno")
with col_curso:
    curso_aluno = st.selectbox("Curso", ["Desenvolvimento de Sistemas", "Administração", "Edificações"])

if st.button("Salvar no Banco"):
    
    if nome_aluno.strip():

        conn_insert = sqlite3.connect(NOME_BANCO, check_same_thread=False)
        cursor_insert = conn_insert.cursor()

        cursor_insert.execute(
            "INSERT INTO tb_alunos (nome, curso) VALUES (?, ?)",
            (nome_aluno.strip(), curso_aluno)
        )

        conn_insert.commit()
        conn_insert.close()
       
    st.success(f"Aluno {nome_aluno} cadastrado com sucesso!")
    st.rerun()
else:
    st.error("Por favor, digite o nome do aluno")

st.divider()

st.subheader("Lista de Alunos Cadastrados")

conn_select = sqlite3.connect(NOME_BANCO, check_same_thread=False)

df_alunos = pd.read_sql_query("SELECT * FROM tb_alunos", conn_select)

conn_select.close()

st.dataframe(df_alunos, use_container_width=True)