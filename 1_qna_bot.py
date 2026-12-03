import os
from langchain_openrouter import ChatOpenRouter
import streamlit as st
if "OPENROUTER_API_KEY" in st.secrets:
    os.environ["OPENROUTER_API_KEY"] = st.secrets["OPENROUTER_API_KEY"]
llm = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free")
st.title("🤖 AI QnA Bot")
st.markdown("My QnA bot with LangChain and Openrouter")
if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)
query = st.chat_input("Ask anything ?")
if query:
    st.session_state.messages.append({"role":"user","content":query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)
    st.chat_message("ai").markdown(res.content)
    st.session_state.messages.append({"role":"ai","content":res.content})