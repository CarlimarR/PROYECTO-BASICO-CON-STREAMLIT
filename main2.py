#PROYECTO INSTALAR EL MODELO POR CUENTA PROPIA

import streamlit as st
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# título
st.title("Hola NG")

# Cargar variables de entorno
load_dotenv()

# Inicializar el modelo

model = init_chat_model("command-r-plus-08-2024", model_provider="cohere")


# Inicializar la memoria
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="Eres un asistente útil y amigable")
    ]

# Interfaz de los mensajes históricos
for message in st.session_state.messages:
    if isinstance(message, SystemMessage):
        continue  # No mostrar mensajes del sistema en la interfaz
    
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(message.content)

# Input del usuario
if prompt := st.chat_input("¿Cuál es el mensaje?"):
    # Mensaje del usuario
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Agregar mensaje humano al historial
    human_message = HumanMessage(content=prompt)
    st.session_state.messages.append(human_message)

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            response = model.invoke(st.session_state.messages)
            assistant_message = AIMessage(content=response.content)
            st.markdown(assistant_message.content)  
            
            # Guardar la respuesta DENTRO del mismo bloque
            st.session_state.messages.append(assistant_message)
