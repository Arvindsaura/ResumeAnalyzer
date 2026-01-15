
import streamlit as st
from ui.theme import apply_theme
from ui.input_ui import input_section
from ui.output_ui import output_section
from core.models import load_models

st.set_page_config(page_title="Resume Intelligence | ATS", layout="wide")
apply_theme()

embedder, generator = load_models()

resume_text, jd_text, analyze = input_section()

if analyze:
    output_section(resume_text, jd_text, embedder, generator)
