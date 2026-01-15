
import torch
import streamlit as st
from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

@st.cache_resource(show_spinner=True)
def load_models():
    embedder = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")

    tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
    model = AutoModelForSeq2SeqLM.from_pretrained(
        "google/flan-t5-base",
        torch_dtype=torch.float32
    ).to("cpu")

    generator = pipeline(
        "text2text-generation",
        model=model,
        tokenizer=tokenizer,
        device=-1,
        max_length=256
    )
    return embedder, generator
