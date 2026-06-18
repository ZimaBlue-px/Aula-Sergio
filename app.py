import streamlit as st
import pandas as pd
import datetime

# 1. Configuração da Página
st.set_page_config(page_title="Helpdesk Etec Elias Nechar", layout="wide", page_icon="📊")

# 2. Inicialização do Estado de Navegação e Dados
if 'pagina' not in st.session_state:
    st.session_state.pagina = 'home'

if 'chamados' not in st.session_state:
    # Dados fictícios iniciais com colunas extras para o Dashboard
    st.session_state.chamados = pd.DataFrame([
        {"ID": 1, "Data": datetime.date(2024, 5, 10), "Local": "Lab 1", "Problema": "PC não liga", "Técnico": "João", "Status": "Finalizado", "Prioridade": "Alta"},
        {"ID": 2, "Data": datetime.date(2024, 5, 12), "Local": "Secretaria", "Problema": "Internet Lenta", "Técnico": "Maria", "Status": "Aberto", "Prioridade": "Crítica"},
        {"ID": 3, "Data": datetime.date(2024, 5, 15), "Local": "Lab 3", "Problema": "Impressora", "Técnico": "João", "Status": "Em Andamento", "Prioridade": "Média"},
    ])

# --- FUNÇÕES DE NAVEGAÇÃO ---
def ir_para_dashboard():
    st.session_state.pagina = 'dashboard'

def ir_para_home():
    st.session_state.pagina = 'home'

# --- TELA 1: HOME (CADASTRO E GRID) ---
if st.session_state.pagina == 'home':
    st.title("Helpdesk - Etec Elias Nechar")
    
    col_nav1, col_nav2 = st.columns([8, 2])
    with col_nav2:
        st.button("Dashboard", on_click=ir_para_dashboard, use_container_width=True)

    # Formulário de Cadastro
    with st.expander("Abrir Novo Chamado"):
        with st.form("novo_ticket"):
            c1, c2, c3 = st.columns(3)
            local = c1.text_input("Local")
            prob = c2.selectbox("Problema", ["Internet", "Hardware", "Software", "Login", "Outros"])
            tec = c3.selectbox("Técnico Responsável", ["João", "Maria", "Carlos", "Equipe TI"])
            prio = st.select_slider("Prioridade", options=["Baixa", "Média", "Alta", "Crítica"])
            
            if st.form_submit_button("Registrar"):
                novo_id = st.session_state.chamados["ID"].max() + 1
                novo_dado = {
                    "ID": novo_id, "Data": datetime.date.today(), "Local": local, 
                    "Problema": prob, "Técnico": tec, "Status": "Aberto", "Prioridade": prio
                }
                st.session_state.chamados = pd.concat([st.session_state.chamados, pd.DataFrame([novo_dado])], ignore_index=True)
                st.success("Ticket registrado!")
                st.rerun()

    st.subheader("Gerenciamento de Chamados")
    editado = st.data_editor(
        st.session_state.chamados,
        column_config={
            "Status": st.column_config.SelectboxColumn("Status", options=["Aberto", "Em Andamento", "Finalizado"], required=True),
            "Prioridade": st.column_config.SelectboxColumn("Prioridade", options=["Baixa", "Média", "Alta", "Crítica"])
        },
        use_container_width=True,
        hide_index=True
    )
    
    if st.button("Salvar Alterações"):
        st.session_state.chamados = editado
        st.toast("Dados salvos com sucesso!")

# --- TELA 2: DASHBOARD ---
elif st.session_state.pagina == 'dashboard':
    st.title("Dashboard de Performance TI")
    
    if st.button("⬅Voltar para Início", on_click=ir_para_home):
        st.rerun()

    df = st.session_state.chamados

    # --- MÉTRICAS ---
    m1, m2, m3, m4 = st.columns(4)
    
    total = len(df)
    finalizados = len(df[df['Status'] == 'Finalizado'])
    em_aberto = total - finalizados
    # Simulação de atraso (ex: tickets abertos há mais de 2 dias)
    atrasados = len(df[(df['Status'] != 'Finalizado')]) 

    m1.metric("Total de Chamados", total)
    m2.metric("Finalizados ", finalizados)
    m3.metric("Em Aberto ", em_aberto)
    m4.metric("Pendentes/Atraso ⚠️", atrasados, delta_color="inverse")

    st.divider()

    # --- GRÁFICOS ---
    g1, g2 = st.columns(2)

    with g1:
        st.subheader("Tickets por Técnico")
        # Conta quantos chamados cada técnico tem
        tec_count = df['Técnico'].value_counts()
        st.bar_chart(tec_count)

    with g2:
        st.subheader("Tipos de Problemas")
        prob_count = df['Problema'].value_counts()
        # Gráfico de área para mostrar volume por tipo
        st.area_chart(prob_count)

    st.subheader("Resumo por Prioridade")
    prio_count = df['Prioridade'].value_counts()
    st.line_chart(prio_count)

