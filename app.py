import os
from google import genai
import streamlit as st

st.set_page_config(page_title="Customer AI Agent", layout="centered")
st.title("🤖 Customer Support AI Agent")

api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY", "")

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
      client = genai.Client(api_key=api_key)
      response = client.models.generate_content(
          model="gemini-1.5-flash",
          contents=prompt,
      )
      reply = response.text
    except Exception as e:
      reply = f"Error: {e}"
  else:
    reply = "Please set the GEMINI_API_KEY in Secrets."

  st.session_state.messages.append({"role": "assistant", "content": reply})
  with st.chat_message("assistant"):
    st.write(reply)
