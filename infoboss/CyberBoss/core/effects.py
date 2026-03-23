import time
import streamlit as st

def typewriter(text, speed=0.02):
    placeholder = st.empty()
    output = ""

    for char in text:
        output += char
        placeholder.markdown(output)
        time.sleep(speed)