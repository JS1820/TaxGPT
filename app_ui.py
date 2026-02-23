"""
Streamlit UI for the TaxGPT chatbot.
Run: streamlit run app_ui.py
"""

import streamlit as st
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from src.chatbot import Chatbot

st.set_page_config(page_title="TaxGPT", page_icon="📊", layout="centered")
st.title("TaxGPT — Financial data chatbot")
st.caption("Semantic search + graph-based retrieval over your financial datasets")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "chatbot" not in st.session_state:
    st.session_state.chatbot = Chatbot(rebuild_index=False)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources"):
                for s in msg["sources"][:3]:
                    st.text(s.get("text", "")[:200] + "…" if len(s.get("text", "")) > 200 else s.get("text", ""))

prompt = st.chat_input("Ask about accounts, transactions, salary, tax, statements…")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching… (first time may take 30–60s while data is indexed)"):
            result = st.session_state.chatbot.ask(prompt)
        st.markdown(result["answer"])
        with st.expander("Retrieved sources"):
            for s in result.get("sources", [])[:5]:
                st.text(s.get("text", "")[:300] + "…" if len(s.get("text", "")) > 300 else s.get("text", ""))

    st.session_state.messages.append({
        "role": "assistant",
        "content": result["answer"],
        "sources": result.get("sources", []),
    })
