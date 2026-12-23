"""Aplicación web de Monty Hall para Streamlit Community Cloud."""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="El dilema de Monty Hall",
    page_icon="🚪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    .block-container { max-width: 1050px; padding-top: 1.2rem; padding-bottom: 1rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).with_name("juego.html").read_text(encoding="utf-8")
components.html(html, height=920, scrolling=True)
