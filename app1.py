# ==========================================================
# Open World Resume Intelligence System
# FULLY GENERATIVE AI VERSION 
# - NO static suggestions
# - Recruiter + Candidate suggestions are AI-generated



# ==========================================================
# PART 1: IMPORT LIBRARIES
# ==========================================================
import streamlit as st
import PyPDF2
import pandas as pd
import matplotlib.pyplot as plt
import time
import torch

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM,
    pipeline,
)


# ==========================================================
# PART 2: PAGE CONFIG
# ==========================================================
st.set_page_config(
    page_title="Resume Intelligence | ATS",
    page_icon="🧠",
    layout="wide"
)


# ==========================================================
# PART 3: UI THEME (NO WHITE BACKGROUND)
# ==========================================================
st.markdown(
    """
    <style>

    /* -------- GLOBAL BACKGROUND -------- */
    html, body, [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #020617, #020617);
        color: #e5e7eb;
        font-family: Inter, sans-serif;
    }

    /* -------- HERO -------- */
    .hero {
        background: linear-gradient(135deg, #1e40af, #7c3aed);
        padding: 45px;
        border-radius: 22px;
        margin-bottom: 35px;
    }

    .hero h1 {
        font-size: 48px;
        font-weight: 900;
        font-style: italic;
        color: #f8fafc;
    }

    .hero p {
        font-size: 18px;
        color: #e0e7ff;
    }

    /* -------- CARD -------- */
    .card {
        background: #020617;
        padding: 30px;
        border-radius: 20px;
        border: 1px solid #334155;
        margin-bottom: 30px;
    }

    /* -------- SECTION TITLES -------- */
    .section-title {
        font-size: 30px;
        font-weight: 900;
        font-style: italic;
        margin-bottom: 18px;
        color: #facc15;
        text-shadow: 0 0 8px rgba(250,204,21,0.7);
    }

    /* -------- BUTTON -------- */
    .stButton>button {
        background: linear-gradient(135deg, #22c55e, #16a34a);
        color: black;
        font-size: 20px;
        font-weight: 900;
        padding: 18px 40px;
        border-radius: 16px;
    }

    /* -------- BULLET POINT -------- */
    .point {
        font-size: 20px;
        font-weight: 800;
        margin-bottom: 14px;
        color: #e5e7eb;
    }

    /* -------- RADIO TEXT FIX -------- */
    div[data-testid="stRadio"] label span {
        color: #ffffff !important;
        font-weight: 900 !important;
        font-size: 20px !important;
        opacity: 1 !important;
        text-shadow: 0 0 8px rgba(255,255,255,0.75) !important;
    }

    div[data-testid="stRadio"] input:checked + div span {
        color: #22c55e !important;
        text-shadow: 0 0 12px rgba(34,197,94,0.9) !important;
    }

    div[data-testid="stRadio"] svg {
        fill: #ffffff !important;
    }

    label:has(+ div[data-testid="stRadio"]) {
        color: #fde047 !important;
        font-weight: 900 !important;
        font-size: 22px !important;
        text-shadow: 0 0 10px rgba(253,224,71,0.9) !important;
    }

    .stFileUploader label {
        color: #ffffff !important;
        font-weight: 900 !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================================
# PART 4: LOAD FREE AI MODELS (NO PAID API, META-SAFE)
# ==========================================================
@st.cache_resource(show_spinner=True)
def get_embedder():
    return SentenceTransformer("all-MiniLM-L6-v2", device="cpu")


@st.cache_resource(show_spinner=True)
def get_generator_pipeline():
    model_name = "google/flan-t5-base"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(
        model_name,
        torch_dtype=torch.float32
    )
    model.to("cpu")
    return pipeline(
        "text2text-generation",
        model=model,
        tokenizer=tokenizer,
        device=-1,
        max_length=256
    )


embedder = get_embedder()
generator = get_generator_pipeline()


# ==========================================================
# PART 5: SKILL VOCAB (ATS STYLE)
# ==========================================================
SKILL_VOCAB = [
    "python","java","c","c++","c#","r","scala","javascript","typescript","bash",
    "data science","data analysis","data analytics","eda",
    "feature engineering","data preprocessing","data cleaning",
    "statistics","probability","linear algebra","optimization","time series",
    "machine learning","supervised learning","unsupervised learning",
    "reinforcement learning","classification","regression","clustering",
    "hyperparameter tuning","cross validation",
    "linear regression","logistic regression","decision tree",
    "random forest","xgboost","lightgbm","catboost",
    "svm","knn","naive bayes","k-means","pca",
    "deep learning","neural networks","cnn","rnn","lstm","gru",
    "autoencoder","gan","backpropagation",
    "nlp","natural language processing","tokenization","lemmatization",
    "stemming","tf-idf","bag of words","word embeddings","word2vec","glove",
    "ner","named entity recognition","sentiment analysis",
    "topic modeling","text classification","text summarization",
    "transformers","attention mechanism","bert","roberta",
    "gpt","t5","flan-t5","llm","large language models",
    "prompt engineering","fine tuning","rag","embeddings",
    "numpy","pandas","scikit-learn","tensorflow","keras","pytorch",
    "spacy","nltk","huggingface","sentence transformers",
    "sql","mysql","postgresql","sqlite","mongodb","redis",
    "spark","pyspark","hadoop","kafka","flink",
    "aws","azure","gcp","cloud computing","s3","ec2","lambda",
    "mlops","mlflow","airflow","kubeflow",
    "docker","kubernetes","containerization",
    "deployment","fastapi","flask","django",
    "streamlit","gradio","rest api","microservices",
    "data visualization","matplotlib","seaborn","plotly","tableau","power bi",
    "git","github","gitlab","jupyter","google colab","vs code","postman"
]


# ==========================================================
# PART 6: HELPER FUNCTIONS
# ==========================================================
def read_pdf(file):
    reader = PyPDF2.PdfReader(file)
    return " ".join(
        [p.extract_text() for p in reader.pages if p.extract_text()]
    )


def extract_skills(text):
    text = text.lower()
    return sorted({s for s in SKILL_VOCAB if s in text})


def semantic_similarity(t1, t2):
    v = embedder.encode(
        [t1, t2],
        convert_to_numpy=True,
        normalize_embeddings=True
    )
    return float(cosine_similarity([v[0]], [v[1]])[0][0])


def proficiency_score(skill_ratio, similarity):
    return round((0.6 * skill_ratio + 0.4 * similarity) * 100, 2)


# ==========================================================
# PART 7: GENERATIVE AI FUNCTIONS
# ==========================================================
def clean_bullets(text, min_len=6):
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    if len(lines) < 3:
        lines = [l.strip() for l in text.split(".") if l.strip()]
    return [l for l in lines if len(l) >= min_len]


def generate_recruiter_view(resume, jd, score, missing):
    prompt = f"""
    You are a technical recruiter.
    Resume summary: {resume[:1000]}
    Job description: {jd[:1000]}
    Candidate score: {score}%
    Missing skills: {', '.join(missing) if missing else 'None'}
    """
    out = generator(prompt)[0]["generated_text"]
    return clean_bullets(out)


def generate_candidate_guidance(resume, jd, score, missing):
    prompt = f"""
    You are a career mentor.
    Resume summary: {resume[:1000]}
    Job description: {jd[:1000]}
    Candidate score: {score}%
    Missing skills: {', '.join(missing) if missing else 'None'}
    """
    out = generator(prompt)[0]["generated_text"]
    return clean_bullets(out)

# ==========================================================
# PART 8: HERO HEADER
# ==========================================================
st.markdown(
    """
    <div class="hero">
        <h1>🧠 Resume Intelligence System</h1>
        <p>Generative AI • ATS Screening • Recruiter & Candidate Insights</p>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================================
# PART 9: INPUT SECTION
# ==========================================================
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📄 Resume</div>', unsafe_allow_html=True)

    resume_mode = st.radio(
        "Resume Input",
        ["Upload PDF", "Paste Text"],
        horizontal=True,
        label_visibility="collapsed"
    )

    st.markdown(
        """
        <div style="
            margin-top:-32px;
            font-size:20px;
            font-weight:900;
            color:#ffffff;
            text-shadow:0 0 8px rgba(255,255,255,0.8);
        ">
            <span style="margin-right:28px;">🔴 Upload PDF</span>
            <span>⚪ Paste Text</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    resume_text = ""

    if resume_mode == "Upload PDF":
        rfile = st.file_uploader("Upload Resume", type=["pdf"])
        if rfile:
            try:
                resume_text = read_pdf(rfile)
            except Exception as e:
                st.error(f"Error reading PDF: {e}")
    else:
        resume_text = st.text_area("Paste Resume Text", height=180)

    st.markdown('</div>', unsafe_allow_html=True)


with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🏢 Job Description</div>', unsafe_allow_html=True)

    jd_mode = st.radio(
        "JD Input",
        ["Upload PDF", "Paste Text"],
        horizontal=True,
        label_visibility="collapsed"
    )

    st.markdown(
        """
        <div style="
            margin-top:-32px;
            font-size:20px;
            font-weight:900;
            color:#ffffff;
            text-shadow:0 0 8px rgba(255,255,255,0.8);
        ">
            <span style="margin-right:28px;">🔴 Upload PDF</span>
            <span>⚪ Paste Text</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    jd_text = ""

    if jd_mode == "Upload PDF":
        jdfile = st.file_uploader("Upload JD", type=["pdf"])
        if jdfile:
            try:
                jd_text = read_pdf(jdfile)
            except Exception as e:
                st.error(f"Error reading PDF: {e}")
    else:
        jd_text = st.text_area("Paste JD Text", height=180)

    st.markdown('</div>', unsafe_allow_html=True)


# ==========================================================
# PART 10: ANALYZE BUTTON
# ==========================================================
analyze = st.button("🚀 Analyze Resume")


# ==========================================================
# PART 11: MAIN PIPELINE
# ==========================================================
if analyze:

    if not resume_text or not jd_text:
        st.warning("Please provide both Resume and Job Description.")

    else:
        progress = st.progress(0)
        for p in [20, 40, 60, 80, 100]:
            time.sleep(0.3)
            progress.progress(p)
        progress.empty()

        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)

        matched = sorted(set(resume_skills) & set(jd_skills))
        missing = sorted(set(jd_skills) - set(resume_skills))

        skill_ratio = len(matched) / max(len(jd_skills), 1)
        similarity = semantic_similarity(resume_text, jd_text)
        score = proficiency_score(skill_ratio, similarity)


        # ---------------- PROFICIENCY ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(
            f"<div class='section-title'>🎯 Overall Proficiency: {score}%</div>",
            unsafe_allow_html=True
        )

        plt.style.use("default")
        fig, ax = plt.subplots(figsize=(6, 3))
        ax.set_facecolor("#0b1220")
        fig.patch.set_facecolor("#0b1220")

        ax.barh(
            ["Skill Match", "Semantic Similarity"],
            [skill_ratio * 100, similarity * 100],
            color=["#22c55e", "#7c3aed"]
        )

        ax.set_xlim(0, 100)
        ax.tick_params(colors="#e5e7eb")

        for spine in ax.spines.values():
            spine.set_edgecolor("#334155")

        ax.set_xlabel("Percent", color="#e5e7eb")
        st.pyplot(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


        # ---------------- SKILL GAP ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("<div class='section-title'>📊 Skill Gap Analysis</div>", unsafe_allow_html=True)

        df = pd.DataFrame({
            "Skill": matched + missing,
            "Status": ["Matched"] * len(matched) + ["Missing"] * len(missing)
        })

        st.dataframe(df, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


        # ---------------- RECRUITER VIEW ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("<div class='section-title'>👔 Recruiter Perspective</div>", unsafe_allow_html=True)

        try:
            recruiter_bullets = generate_recruiter_view(
                resume_text, jd_text, score, missing
            )
            for line in recruiter_bullets[:7]:
                st.markdown(
                    f"<div class='point'>👉 {line}</div>",
                    unsafe_allow_html=True
                )
        except Exception as e:
            st.error(f"Generation error (Recruiter Perspective): {e}")

        st.markdown('</div>', unsafe_allow_html=True)


        # ---------------- CANDIDATE GUIDANCE ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(
            "<div class='section-title'>🎓 Candidate Improvement Roadmap</div>",
            unsafe_allow_html=True
        )

        try:
            candidate_bullets = generate_candidate_guidance(
                resume_text, jd_text, score, missing
            )
            for line in candidate_bullets[:8]:
                st.markdown(
                    f"<div class='point'>👉 {line}</div>",
                    unsafe_allow_html=True
                )
        except Exception as e:
            st.error(f"Generation error (Candidate Roadmap): {e}")

        st.markdown('</div>', unsafe_allow_html=True)
