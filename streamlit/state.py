import streamlit as st

def init_state():
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! I'm UMAMI. "
                    "I'm your personal cooking assistant, I can give you ideas for your meals."
                )
            }
        ]