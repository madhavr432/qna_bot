# AI QnA Bot

A conversational AI Q&A web application built with **Streamlit**, **LangChain**, and **OpenRouter**, powered by the `nvidia/nemotron-3-ultra-550b-a55b:free` model.

**Live Demo:** [https://qnabot-madhavr432.streamlit.app/](https://qnabot-madhavr432.streamlit.app/)

## Features
- Interactive chat interface built with Streamlit (`st.chat_message` and `st.chat_input`)
- Session-based conversation history
- Secure API key management using Streamlit Secrets

## Tech Stack
- [Streamlit](https://streamlit.io/)
- [LangChain](https://www.langchain.com/) (`langchain-openrouter`)
- [OpenRouter API](https://openrouter.ai/)

## Local Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/madhavr432/qna_bot.git](https://github.com/madhavr432/qna_bot.git)
   cd qna_bot
Create and activate a virtual environment (optional but recommended):

Bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
Install dependencies:

Bash
pip install -r requirements.txt
Configure your API key:
Copy .streamlit/secrets.toml.example to .streamlit/secrets.toml and add your OpenRouter API key:

Ini, TOML
OPENROUTER_API_KEY = "sk-or-v1-your-actual-api-key-here"

Run the app:

Bash

streamlit run 1_qna_bot.py
