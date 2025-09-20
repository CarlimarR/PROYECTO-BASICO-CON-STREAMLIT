#PROYECTO INSTALAR EL MODELO EJEMPLO DEL PROFFE


import streamlit as st
import getpass
import os
from langchain.chat_models import init_chat_model   # Este es el modelo de la IA 
from dotenv import load_dotenv  # Carga las variables de entorno (la que lee el API Key)
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

#titulo
st.title("Hola NG")


load_dotenv()     # Esto lee el archivo .env y carga las variables de entorno

model = init_chat_model("command-r-plus-08-2024", model_provider="cohere")


#memoria

initial_message = SystemMessage(
    content="""

        Eres un asistente util y amigable
        
        """)

#inicializar la memoria y verifica si hay mensajes en el historial
if "messages" not in st.session_state:
    st.session_state.messages = [initial_message]

def get_role(message):
    if isinstance(message, HumanMessage):
        return "user"
    elif isinstance(message, AIMessage):
        return "assistant"
    elif isinstance(message, SystemMessage):
        return "system"
    else:
        return "user"

#interfaz de los mensajes
for msg in st.session_state.messages:
    role = get_role(msg)
    if role !="system":
        with st.chat_message(role): #identifica de quien es el mensaje.
            st.markdown(msg.content) #el markdown pone bonito el cpntenido del mensaje. y pinta el contenido

#esto es para que el usuario pueda escribir
if prompt := st.chat_input("cual es el mensaje?"): #input del usuario
    user_message = HumanMessage(content=prompt)
    st.session_state.messages.append(user_message)

    with st.chat_message("user"): #mensaje del usuario
        st.markdown(prompt) #contenido del mensaje


#RESPUESTA DEL ASISTENTE
#esto es para que el asistente pueda responder
    with st.chat_message("assistant"): #mensaje del asistente
        response = model.invoke(st.session_state.messages) #respuesta del asistente
#        assistant_message = AIMessage(content=response.content)
        assistant_message = response
        print(assistant_message)
        st.markdown(assistant_message.content) #muestra la respuesta


    st.session_state.messages.append(assistant_message) #guarda la respuesta en la memoria

