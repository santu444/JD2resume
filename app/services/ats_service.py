import re

def extract_keywords(text: str):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    return set(words)


def analyze_resume(job_description: str, resume: str):
    jd_words = extract_keywords(job_description)
    resume_words = extract_keywords(resume)

    matched = jd_words.intersection(resume_words)
    missing = jd_words - resume_words

    if not jd_words:
        score = 0
    else:
        score = int((len(matched) / len(jd_words)) * 100)

    return {
        "match_score": score,
        "matched_keywords": list(matched),
        "missing_keywords": list(missing)
    }