import os
import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Customer AI Agent", layout="centered")
st.title("🤖 Customer Support AI Agent")

# Streamlit secrets ya environment se key fetch karein
api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY", "")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        system_instruction="You are a polite, helpful customer service assistant for an e-commerce platform.",
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Ask a question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    if api_key:
        response = model.generate_content(prompt)
        reply = response.text
    else:
        reply = "Please set the GEMINI_API_KEY in Secrets."

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
