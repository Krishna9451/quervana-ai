import streamlit as st
import requests

st.set_page_config(page_title="Quervana AI", page_icon="🤖")
st.title("Quervana AI")
st.caption("Your intelligent customer support assistant")
if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question=st.chat_input("Ask a question")
if question:
    with st.chat_message("user"):
        st.write(question)
    try:
        with st.spinner("Searching the knowledge base..."):
            response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"question": question}
            )
            answer = response.json()["answer"]
    except requests.exceptions.RequestException:
        answer = "I'm having trouble connecting to the Service. Please try again later."

    with st.chat_message("assistant"):
        st.write(answer)
    
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
