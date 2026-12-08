import requests
import streamlit as st

st.title("🩺 Medical Procedure Code Assistant")

if "history" not in st.session_state:
    st.session_state.history = []

for role, text in st.session_state.history:
    st.chat_message(role).write(text)

if prompt := st.chat_input("Describe your health issue..."):
    st.chat_message("user").write(prompt)
    reply = requests.post("http://localhost:8000/chat", json={"message": prompt}).json()["reply"]
    st.chat_message("assistant").write(reply)
    st.session_state.history += [("user", prompt), ("assistant", reply)]
