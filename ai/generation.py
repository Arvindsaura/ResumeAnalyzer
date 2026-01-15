
from utils.text_utils import clean_bullets

def recruiter_view(generator, resume, jd, score, missing):
    prompt = f"Recruiter view"
    return clean_bullets(generator(prompt)[0]["generated_text"])

def candidate_guidance(generator, resume, jd, score, missing):
    prompt = f"Candidate guidance"
    return clean_bullets(generator(prompt)[0]["generated_text"])
