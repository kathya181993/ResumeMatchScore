import streamlit as st
import ollama

st.title("🏠 AI Elderly Safety Companion")

user_response = st.text_area("How are you feeling today?")

if st.button("Analyze"):

    if user_response == "":
        st.error("⚠ No response. Notify family.")
    else:

        prompt = f"""
You are an elderly health assistant.

Analyze the user's response.

Reply with ONLY one word:
SAFE
CONCERNING
EMERGENCY

User:
{user_response}
"""

        response = ollama.chat(
            model="llama3.2",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        result = response["message"]["content"]

        st.write("AI Decision:", result)

        if "SAFE" in result:
            st.success("Everything looks good 😊")

        elif "CONCERNING" in result:
            st.warning("Please contact family.")

        else:
            st.error("🚨 Emergency! Notify family immediately.")