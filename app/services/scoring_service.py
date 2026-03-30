import re

def normalize_text(text: str):
    return set(re.findall(r"\b[a-zA-Z]+\b", text.lower()))

def calculate_match_score(job_description: str, resume_text: str) -> int:
    jd_words = normalize_text(job_description)
    resume_words = normalize_text(resume_text)

    if not jd_words:
        return 0

    overlap = jd_words.intersection(resume_words)
    score = int((len(overlap) / len(jd_words)) * 100)
    return min(score, 100)