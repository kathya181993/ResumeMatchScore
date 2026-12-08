
import subprocess
import time
import xml.etree.ElementTree as ET
import re
import streamlit as st
import urllib as url

def send_whatsapp(number, message):

  
        # Step 2: Open WhatsApp chat
        print("Step 2: Opening WhatsApp...")

        number = number.replace("+", "").replace(" ", "")
        whatsapp_url = f"https://wa.me/{number}"
        command = f'adb shell am start -a android.intent.action.VIEW -d "https://wa.me/{number}"'

        subprocess.run(command, shell=True)
        command = f'adb shell input text "{message.replace(" ", "%s")}"'

        subprocess.run(command, shell=True)
        subprocess.run("adb shell input tap 1000 2200", shell=True)

     