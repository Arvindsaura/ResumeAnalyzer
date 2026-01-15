
import streamlit as st
from utils.text_utils import extract_skills
from core.scoring import semantic_similarity, proficiency_score
from ai.generation import recruiter_view, candidate_guidance

def output_section(resume_text, jd_text, embedder, generator):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched = list(set(resume_skills) & set(jd_skills))
    missing = list(set(jd_skills) - set(resume_skills))

    skill_ratio = len(matched) / max(len(jd_skills), 1)
    similarity = semantic_similarity(embedder, resume_text, jd_text)
    score = proficiency_score(skill_ratio, similarity)

    st.write(f"Overall Proficiency: {score}%")

    for line in recruiter_view(generator, resume_text, jd_text, score, missing):
        st.write("-", line)

    for line in candidate_guidance(generator, resume_text, jd_text, score, missing):
        st.write("-", line)
