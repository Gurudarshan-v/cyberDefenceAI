import streamlit as st

def load_styles():
    st.markdown("""
    <style>
    body {
        background: black;
        color: cyan;
    }

    h1 {
        text-align: center;
        color: cyan;
        text-shadow: 0 0 20px cyan;
    }

    .stButton>button {
        border: 2px solid cyan;
        background: transparent;
        color: cyan;
    }

    .stButton>button:hover {
        background: cyan;
        color: black;
    }
    </style>
    """, unsafe_allow_html=True)