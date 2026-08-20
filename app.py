import os
import google.generativeai as genai
import streamlit as st

st.set_page_config(page_title="Customer AI Agent", layout="centered")
st.title("🤖 Customer Support AI Agent")

api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY", "")

active_model = None
if api_key:
    genai.configure(api_key=api_key)
    try:
        # Dynamically list models that support generateContent
        supported_models = [
            m.name for m in genai.list_models()
            if 'generateContent' in m.supported_generation_methods
        ]
        if supported_models:
            # Pick first available model (e.g., models/gemini-1.5-flash or gemini-pro)
            active_model = genai.GenerativeModel(supported_models[0])
    except Exception as e:
        st.error(f"Error fetching models: {e}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Ask a question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    if not api_key:
        reply = "Please set the GEMINI_API_KEY in Streamlit Secrets."
    elif not active_model:
        reply = "Could not find an active model with generateContent support for this API key."
    else:
        try:
            response = active_model.generate_content(prompt)
            reply = response.text
        except Exception as e:
            reply = f"Error: {e}"

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
