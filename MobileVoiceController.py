import streamlit as st
import streamlit_mic_recorder as mic
import ollama as llma
import pandas as pd
from faster_whisper import WhisperModel as wp

def Message():

    st.text("input your voice command to phone")

    voicenote= mic.speech_to_text(start_prompt="Start recording",stop_prompt="stop recording",language="te")
    if voicenote:    
        st.text(voicenote) 
        response=llma.chat(model="llama3.2",messages=[{ "role": "user",
                        "content": f"Translate this Telugu text into exact text in English: {voicenote}"}])

        english_message=st.text(response["message"])
        st.write("English translation:", english_message)

        return english_message

