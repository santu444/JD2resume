def calculate_match_score(job_description, skills):
    jd_words = set(job_description.lower().split())
    skill_words = set(skill.strip().lower() for skill in skills.split(","))

    matches = jd_words.intersection(skill_words)

    if not jd_words:
        return 0

    return round((len(matches) / len(jd_words)) * 100, 2)