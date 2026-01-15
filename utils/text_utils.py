
from core.skills import SKILL_VOCAB

def extract_skills(text):
    text = text.lower()
    return sorted({s for s in SKILL_VOCAB if s in text})

def clean_bullets(text, min_len=6):
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    if len(lines) < 3:
        lines = [l.strip() for l in text.split(".") if l.strip()]
    return [l for l in lines if len(l) >= min_len]
