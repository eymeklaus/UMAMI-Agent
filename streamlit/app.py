import streamlit as st
from agent import ask_database
from state import init_state

st.title("🍽️ UMAMI")
st.caption("Ask me about recipes, ingredients, food sensitivities, ingredient substitutions, and recipe nutrition.")

init_state()

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Ask a recipe question"):

    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    try:
        reply = ask_database(prompt)
    except Exception as e:
        reply = f"Error: {e}"

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)


    