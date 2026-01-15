
import streamlit as st
from utils.pdf_utils import read_pdf

def input_section():
    resume_text = ""
    jd_text = ""
    col1, col2 = st.columns(2)

    with col1:
        resume_mode = st.radio("Resume Input", ["Upload PDF", "Paste Text"])
        if resume_mode == "Upload PDF":
            f = st.file_uploader("Upload Resume", type=["pdf"])
            if f:
                resume_text = read_pdf(f)
        else:
            resume_text = st.text_area("Paste Resume Text")

    with col2:
        jd_mode = st.radio("JD Input", ["Upload PDF", "Paste Text"])
        if jd_mode == "Upload PDF":
            f = st.file_uploader("Upload JD", type=["pdf"])
            if f:
                jd_text = read_pdf(f)
        else:
            jd_text = st.text_area("Paste JD Text")

    analyze = st.button("Analyze Resume")
    return resume_text, jd_text, analyze
