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
    try:
        
        st.session_state.messages.append({"role":"user","content":query})
        st.chat_message("user").markdown(query)
        res = llm.invoke(st.session_state.messages)
        st.chat_message("ai").markdown(res.content)
        st.session_state.messages.append({"role":"ai","content":res.content})
    except Exception as e:
        error_msg = str(e).lower()
        if "429" in error_msg or "rate limit" in error_msg:
            st.warning("We are currently experiencing high traffic please try again later.")
        else:
            st.warning("AI service is temporarily unavailable and to try again later")