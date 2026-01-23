import streamlit as st
import requests

st.set_page_config(page_title="AI Study Buddy")

st.title("AI Study Buddy 📘")

query = st.text_input("Ask your question")

if st.button("Send"):
    if query:
        response = requests.post(
            st.warning("Backend not deployed yet"),  # or deployed backend URL
            json={"query": query}
        )
        st.write(response.json()["response"])