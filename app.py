# -*- coding: utf-8 -*-
"""
Created on Thu Nov  6 19:54:43 2025

@author: Anvitha
"""
import streamlit as st
import speech_recognition as sr
from openai import OpenAI
from gtts import gTTS
from io import BytesIO


client = OpenAI(api_key="your_api_key")

st.title("🪄 Riverwood Voice Assistant")
st.write("Namaste Sir! Main Riverwood AI hoon — bolo, aap kya puchna chahte ho? 🎙")


recognizer = sr.Recognizer()


if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "system", "content": "You are a friendly AI assistant who speaks in Hindi-English mix and gives helpful updates."}
    ]


for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.write(f"🧑‍💼 You: {msg['content']}")
    elif msg["role"] == "assistant":
        st.write(f"🤖 Riverwood AI: {msg['content']}")

if st.button("🎤 Start Talking"):
    with sr.Microphone() as source:
        st.info("🎙 Listening... please speak now.")
        audio_data = recognizer.listen(source, phrase_time_limit=5)
        st.success("✅ Got it! Processing...")

        try:
            
            user_input = recognizer.recognize_google(audio_data)
            st.write(f"🧑‍💼 You said: {user_input}")

            
            st.session_state["messages"].append({"role": "user", "content": user_input})

          
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state["messages"]
            )

            reply = response.choices[0].message.content

            
            st.session_state["messages"].append({"role": "assistant", "content": reply})
            st.write(f"🤖 Riverwood AI: {reply}")

            
            tts = gTTS(reply, lang='hi')
            audio_bytes = BytesIO()
            tts.write_to_fp(audio_bytes)
            audio_bytes.seek(0)
            st.audio(audio_bytes, format='audio/mp3')

        except sr.UnknownValueError:
            st.error("😅 Sorry, I couldn’t understand that. Try again!")
        except Exception as e:
            st.error(f"⚠ Error: {e}")