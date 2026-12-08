
import streamlit as st
import streamlit_mic_recorder as mic
import ollama as llma
import whatsapp

def Message():
    st.text("Input your voice command to phone")

    voicenote = mic.speech_to_text(
        start_prompt="Start recording",
        stop_prompt="Stop recording",
        language="te"
    )

    if voicenote:
        st.text(voicenote)

        response = llma.chat(
            model="llama3.2",
            messages=[{
                "role": "user",
                "content": f"Translate this Telugu text into exact sentence in English with out altering it: {voicenote}"
            }]
        )

        message = response["message"]["content"]

        st.write("English translation:", message)

        return message

    return None


contacts = {
    "Vijaya": "8500343586",
    "Venkat": "8008103838",
    "Revathi": "9491875817",
    "Dinesh": "9953302591"
}

message = Message()
whatsapp.send_whatsapp("8500343586", "HI")
if message:
    for name, number in contacts.items():
        if name.lower() in message.lower():
            whatsapp.send_whatsapp("8500343586", "HI")
