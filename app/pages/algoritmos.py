from typing import Any
import streamlit as st

from agents.narrador import agente_narrador

st.title(body="Trilha 1 - Algoritmos")
with st.chat_message(name="user"):
    # response: Any = agente_narrador.invoke({
    #     "messages": [
    #         {"role": "user", "content": "Pergunta: O que é uma função em matemática?\nResposta do aluno: Uma função é uma relação entre dois conjuntos onde cada elemento do primeiro conjunto está associado a exatamente um elemento do segundo conjunto.\nRespostas esperadas: 1. Uma função é uma relação que associa cada elemento de um conjunto a exatamente um elemento de outro conjunto.\n2. Em matemática, uma função é uma regra que atribui a cada elemento de um conjunto um único elemento de outro conjunto."}
    #     ]
    # })
    # st.write(response["messages"][-1].content)
    st.write("MOCADO")

col1, col2, col3 = st.columns([1, 1, 1])

with col2:
    # O use_container_width faz o botão preencher a coluna do meio inteira
    if st.button(label="Avançar", use_container_width=True):
        st.write("Você avançou!")

