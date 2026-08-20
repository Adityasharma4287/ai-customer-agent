import os
import google.generativeai as genai
import streamlit as st

st.set_page_config(page_title="Customer AI Agent", layout="centered")
st.title("🤖 Customer Support AI Agent")

# Streamlit secrets ya environment se key load karein
api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY", "")

if api_key:
    genai.configure(api_key=api_key)
    # Available model names fallback chain
    for model_id in ["gemini-1.5-flash-8b", "gemini-1.5-pro", "gemini-pro"]:
        try:
            model = genai.GenerativeModel(model_id)
            break
        except Exception:
            continue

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
        try:
            response = model.generate_content(prompt)
            reply = response.text
        except Exception as e:
            reply = f"Error: {e}"
    else:
        reply = "Please set the GEMINI_API_KEY in Secrets."

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
