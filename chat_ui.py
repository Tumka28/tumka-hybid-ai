import streamlit as st
import requests

st.set_page_config(page_title="Hybrid AI", page_icon="🤖")

st.title("🤖 Hybrid AI Chatbot")

user_input = st.text_input("📝 Асуултаа оруул:")

if st.button("Send") and user_input.strip():
    try:
        response = requests.post(
            "http://127.0.0.1:5000/chat",
            json={"message": user_input}
        )
        st.write("**AI:**", response.json().get("reply", "⚠️ AI хариу өгөөгүй"))
    except Exception as e:
        st.error(f"Сүлжээний алдаа: {e}")

