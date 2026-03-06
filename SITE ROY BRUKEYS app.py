import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="ROY BRUKEYS | ULTIMATE", page_icon="⚡", layout="wide")

# --- DATABASE SIMPLES (Cria um arquivo de texto para salvar suas notas) ---
DB_FILE = "database_roy.txt"
if not os.path.exists(DB_FILE):
    with open(DB_FILE, "w") as f:
        f.write("Sistema Iniciado - Log de Elite\n")

# --- DESIGN MASCULINO E BARRA DE ROLAGEM ---
st.markdown("""
    <style>
    .stApp { background-color: #0a192f; color: #e6f1ff; }
    ::-webkit-scrollbar { width: 10px; }
    ::-webkit-scrollbar-track { background: #0a192f; }
    ::-webkit-scrollbar-thumb { background: #64ffda; border-radius: 5px; }
    .stButton>button { width: 100%; border: 1px solid #64ffda; background-color: transparent; color: #64ffda; font-weight: bold; transition: 0.5s; }
    .stButton>button:hover { background-color: #64ffda; color: #0a192f; box-shadow: 0 0 15px #64ffda; }
    </style>
    """, unsafe_allow_html=True)

# --- SISTEMA DE LOGIN (OPÇÃO A) ---
if 'autenticado' not in st.session_state:
    st.session_state['autenticado'] = False

if not st.session_state['autenticado']:
    st.title("🔐 ACESSO RESTRITO - ROY BRUKEYS")
    senha = st.text_input("Insira a Chave Mestra", type="password")
    if st.button("DESBLOQUEAR SISTEMA"):
        if senha == "ROY123": # <--- Altere sua senha aqui!
            st.session_state['autenticado'] = True
            st.rerun()
        else:
            st.error("ACESSO NEGADO: Chave Incorreta.")
    st.stop()

# --- INTERFACE PRINCIPAL APÓS LOGIN ---
st.title("ROY BRUKEYS ⚡ PLATINUM")
st.write(f"Usuário: **Administrador Principal** | Status: **Seguro**")

# --- BANCO DE DADOS (OPÇÃO B) ---
with st.sidebar:
    st.header("🗄️ BANCO DE DADOS")
    nova_nota = st.text_area("Adicionar Nota/Chave:")
    if st.button("SALVAR NO DISCO"):
        with open(DB_FILE, "a") as f:
            f.write(nova_nota + "\n")
        st.success("Dados Gravados!")
    
    st.write("---")
    st.write("📜 **Logs Recentes:**")
    with open(DB_FILE, "r") as f:
        logs = f.readlines()
        for log in logs[-5:]: # Mostra as últimas 5
            st.caption(log)

# --- GRÁFICOS DE RADAR / SALA DE GUERRA (OPÇÃO C) ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📡 Monitoramento de Ativos")
    df_radar = pd.DataFrame(dict(
        r=[90, 85, 95, 70, 80],
        theta=['Segurança','Velocidade','Estabilidade','Criptografia','Uptime']))
    fig = px.line_polar(df_radar, r='r', theta='theta', line_close=True)
    fig.update_traces(fill='toself', line_color='#64ffda')
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#64ffda")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📈 Tráfego do Sistema")
    chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['Alpha', 'Beta', 'Gamma'])
    st.line_chart(chart_data)

# --- FUNÇÕES DE BOTÃO ---
st.write("---")
c1, c2, c3, c4 = st.columns(4)
c1.button("LIMPAR CACHE")
c2.button("BACKUP TOTAL")
c3.button("SCANNER REDE")
if c4.button("LOGOUT"):
    st.session_state['autenticado'] = False
    st.rerun()

st.success("SISTEMA OPERACIONAL - TUDO PRONTO, ROY.")
