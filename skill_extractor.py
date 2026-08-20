"""
skill_extractor.py
Extracts known skills from a piece of text (resume or job description)
by matching against our skills database.
"""

import json


def load_skills_database():
    """
    Loads the master list of skills from data/skills_database.json
    """
    with open("data/skills_database.json", "r") as file:
        data = json.load(file)
    return data["skills"]


def extract_skills(text):
    """
    Takes a piece of text (resume or JD) and returns a list of
    skills found in it, based on our skills database.
    """
    text_lower = text.lower()
    all_skills = load_skills_database()

    found_skills = []
    for skill in all_skills:
        if skill.lower() in text_lower:
            found_skills.append(skill)

    return found_skills


def compare_skills(resume_skills, jd_skills):
    """
    Compares resume skills against JD skills.
    Returns matching skills and missing skills.
    """
    resume_set = set(resume_skills)
    jd_set = set(jd_skills)

    matching_skills = list(resume_set & jd_set)   # present in both
    missing_skills = list(jd_set - resume_set)    # in JD but not in resume

    return matching_skills, missing_skills