#chatbot com interface visual

#Streamlit -> criar front e back com python
# IA usada -> ChatGPT

#pip install openai streamlit
#streamlit run main.py

import streamlit as st
from openai import OpenAI

modelo_ia = OpenAI(api_key="OPENAI_API_KEY")

st.write("# Chatbot com IA")

if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] =[] #cookies

texto_usuario = st.chat_input("Digite sua mensagem")

for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

if texto_usuario:
    #nome
    #user
    #assistent
    st.chat_message("user").write(texto_usuario)
    mensagem_usuario = {"role":"user", "content":texto_usuario}
    st.session_state["lista_mensagens"].append(mensagem_usuario)

    resposta_ia = modelo_ia.chat.completions.create(
        messages=st.session_state["lista_mensagens"],
        model="gpt-3.5-turbo"
    )

    texto_resposta_ia = resposta_ia.choices[0].message.content

    st.chat_message("assistant").write(texto_resposta_ia)
    mensagem_ia= {"role":"assistant","content":texto_resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)
