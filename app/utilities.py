def calculate_keyword_match(job_description: str, skills: str) -> float:
    jd_words = set(job_description.lower().split())
    skill_words = set(skills.lower().split())

    if not jd_words:
        return 0.0

    common = jd_words.intersection(skill_words)
    score = (len(common) / len(jd_words)) * 100
    return round(score, 2)