import streamlit as st
import random
import time

# Configuração da página
st.set_page_config(page_title="Tigrinho Simulator", page_icon="🐯")

st.title("🐯 Tigrinho Simulator")
st.subheader("A sorte está lançada (e o dinheiro é de mentira)!")

# Inicializa a banca no estado do navegador
if 'banca' not in st.session_state:
    st.session_state.banca = 500

st.sidebar.metric("Sua Banca", f"R$ {st.session_state.banca}")

# Interface de aposta
aposta = st.number_input("Valor da Aposta:", min_value=1, max_value=st.session_state.banca, value=10)

if st.button("🎰 GIRAR!"):
    if st.session_state.banca >= aposta:
        st.session_state.banca -= aposta
        
        # Símbolos e Pesos
        simbolos = ['🍎', '🔔', '💎', '🐯']
        pesos = [45, 30, 20, 5]
        
        # Animação fake
        placeholder = st.empty()
        for _ in range(5):
            fake_res = [random.choice(simbolos) for _ in range(3)]
            placeholder.header(f"| {fake_res[0]} | {fake_res[1]} | {fake_res[2]} |")
            time.sleep(0.1)
        
        # Resultado real
        res = random.choices(simbolos, weights=pesos, k=3)
        placeholder.header(f"| {res[0]} | {res[1]} | {res[2]} |")
        
        # Lógica de prêmio
        if res[0] == res[1] == res[2]:
            if res[0] == '🐯':
                mult = 100
                st.balloons()
            elif res[0] == '💎': mult = 20
            elif res[0] == '🔔': mult = 10
            else: mult = 5
            
            ganho = aposta * mult
            st.session_state.banca += ganho
            st.success(f"🔥 GANHOU R$ {ganho}!")
        else:
            st.error("Perdeu! O Tigre agradece.")
        
        # Força o refresh da banca na barra lateral
        st.rerun()
    else:
        st.warning("Acabou o milho, acabou a pipoca! (Sem saldo)")

if st.button("Resetar Banca"):
    st.session_state.banca = 500
    st.rerun()