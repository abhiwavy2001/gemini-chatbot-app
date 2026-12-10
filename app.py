import os
import streamlit as st
from dotenv import load_dotenv
from chatbot import ChatBot

load_dotenv()

def get_api_key():
    try:
        return st.secrets["GEMINI_API_KEY"]   # used online
    except Exception:
        return os.getenv("GEMINI_API_KEY")    # used on your computer

st.title("Kerala Travel Assistant Chatbot")

# Create the bot and the message list only once
if "bot" not in st.session_state:
    st.session_state.bot = ChatBot(
        api_key=os.getenv("GEMINI_API_KEY"),
        model="gemini-3.5-flash-lite",
        system_prompt="You are a Kerala Travel Assistant. Keep answers under 100 words."
    )
    st.session_state.messages = []

if st.sidebar.button("Reset"):
    st.session_state.bot.reset()
    st.session_state.messages = []

# Show the earlier messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# The input box at the bottom
user_input = st.chat_input("Ask me anything about travelling in Kerala")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

  
          

    answer = st.session_state.bot.ask(user_input)
    if answer is None:
        answer = "Sorry, I could not get an answer. Please try again."

    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.write(answer)