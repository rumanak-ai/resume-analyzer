"""
scoring.py
Contains logic to calculate the Job Match Percentage (using TF-IDF
and cosine similarity) and a simple ATS-style Resume Score based
on skill matching.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match_percentage(resume_text, jd_text):
    """
    Compares resume text and job description text using TF-IDF
    and cosine similarity, and returns a match percentage (0-100).
    """
    documents = [resume_text, jd_text]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_score = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0][0]

    match_percentage = round(similarity_score * 100, 2)
    return match_percentage


def calculate_ats_score(matching_skills, jd_skills):
    """
    Calculates a simple ATS-style score based on how many of the
    JD's required skills are present in the resume.
    Returns a score out of 100.
    """
    if len(jd_skills) == 0:
        return 0

    score = (len(matching_skills) / len(jd_skills)) * 100
    return round(score, 2)
def calculate_education_match(resume_text, jd_text):
    """
    Checks if the education qualification mentioned in the JD
    is also mentioned in the resume. Returns a score out of 100
    and a short explanation.
    """
    education_keywords = [
        "bca", "b.tech", "btech", "mca", "m.tech", "mtech",
        "b.sc", "bsc", "m.sc", "msc", "be", "b.e", "me", "m.e",
        "bachelor", "master", "phd", "diploma"
    ]

    resume_lower = resume_text.lower()
    jd_lower = jd_text.lower()

    jd_education_found = [word for word in education_keywords if word in jd_lower]
    matched_education = [word for word in jd_education_found if word in resume_lower]

    if not jd_education_found:
        return 100, "No specific education requirement mentioned in the job description."

    score = round((len(matched_education) / len(jd_education_found)) * 100, 2)

    if score == 100:
        explanation = "Your education matches what the job description is looking for."
    elif score > 0:
        explanation = "Your education partially matches the job description's requirements."
    else:
        explanation = "Your resume does not mention the education qualification the job description is looking for."

    return score, explanation


def calculate_experience_match(resume_text, jd_text):
    """
    Looks for years-of-experience mentions in both the JD and the resume,
    and gives a simple comparison score.
    """
    import re

    jd_years = re.findall(r'(\d+)\s*\+?\s*years?', jd_text.lower())
    resume_years = re.findall(r'(\d+)\s*\+?\s*years?', resume_text.lower())

    if not jd_years:
        return 100, "No specific experience requirement mentioned in the job description."

    jd_required_years = int(jd_years[0])

    if not resume_years:
        return 40, "We couldn't find a clear mention of years of experience in your resume."

    resume_years_found = max(int(y) for y in resume_years)

    if resume_years_found >= jd_required_years:
        return 100, f"Your experience ({resume_years_found}+ years) meets or exceeds the job's requirement ({jd_required_years}+ years)."
    else:
        score = round((resume_years_found / jd_required_years) * 100, 2)
        return score, f"Your experience ({resume_years_found} years) is below the job's requirement ({jd_required_years}+ years)."


def calculate_project_relevance(resume_text, jd_skills):
    """
    Checks how many of the JD's required skills appear near the word
    'project' in the resume, as a simple way to estimate project relevance.
    """
    if not jd_skills:
        return 0, "No skills found in the job description to compare against."

    resume_lower = resume_text.lower()

    if "project" not in resume_lower:
        return 30, "We couldn't find a clear 'Projects' section in your resume."

    relevant_skills_in_resume = [skill for skill in jd_skills if skill.lower() in resume_lower]
    score = round((len(relevant_skills_in_resume) / len(jd_skills)) * 100, 2)

    explanation = f"Found {len(relevant_skills_in_resume)} out of {len(jd_skills)} required skills reflected in your resume, including project areas."

    return score, explanation