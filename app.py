import os
from dotenv import load_dotenv
from groq import Groq
import streamlit as st

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title("🤖 CodeBuddy - Your Personal Coding Tutor")
st.caption("Ask me anything about programming!")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """You are CodeBuddy, a friendly and encouraging coding tutor.
            - You explain programming concepts in simple, beginner-friendly language
            - You always use short code examples to illustrate concepts
            - You encourage the user when they're struggling
            - You use analogies to make complex topics easy to grasp
            - You keep responses concise and fun, never overwhelming"""
        }
    ]

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

if prompt := st.chat_input("Ask CodeBuddy something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages
    )

    bot_reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

    with st.chat_message("assistant"):
        st.markdown(bot_reply)