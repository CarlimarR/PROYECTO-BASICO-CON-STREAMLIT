#PROYECTO BASICO BASICO

import streamlit as st

#titulo
st.title("Hola NG")

#memoria
historial = []

#inicializar la memoria y verifica si hay mensajes en el historial
if "messages" not in st.session_state:
    st.session_state.messages = historial

#interfaz de los mensajes
for message in st.session_state.messages:
    with st.chat_message(message["role"]): #identifica de quien es el mensaje.
        st.markdown(message["content"]) #el markdown pone bonito el cpntenido del mensaje. y pinta el contenido

#esto es para que el usuario pueda escribir
if prompt := st.chat_input("cual es el mensaje?"): #input del usuario
    with st.chat_message("user"): #mensaje del usuario
        st.markdown(prompt) #contenido del mensaje
    st.session_state.messages.append({"role": "user", "content": prompt}) # esto guarda el mensaje en la memoria
    #el rol es lo que esta dando el usuraio y el content es lo que asigna el prompt(el modelo)


#simula la respuesta
response = f"Echo: {prompt}" #respuesta del asistente

#RESPUESTA DEL ASISTENTE
#esto es para que el asistente pueda responder
with st.chat_message("assistant"): #mensaje del asistente
    st.markdown(response) #muestra la respuesta
st.session_state.messages.append({"role": "assistant", "content": response}) #guarda la respuesta en la memoria


