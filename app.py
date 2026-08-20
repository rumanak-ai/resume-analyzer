"""
app.py
The main entry point for the Streamlit application.
This file only handles the UI — no analysis logic lives here.
"""

import streamlit as st
from config import APP_TITLE, APP_DESCRIPTION, ALLOWED_FILE_TYPES
from resume_parser import extract_text_from_pdf, clean_text
from jd_parser import clean_jd_text
from skill_extractor import extract_skills, compare_skills
from scoring import (
    calculate_match_percentage,
    calculate_ats_score,
    calculate_education_match,
    calculate_experience_match,
    calculate_project_relevance,
)
from llm_engine import get_ai_analysis

st.set_page_config(page_title=APP_TITLE, layout="centered")
st.title(APP_TITLE)
st.write(APP_DESCRIPTION)
st.divider()

# ---------- Step 1: Resume Upload ----------
st.subheader("Step 1: Upload Your Resume")
uploaded_file = st.file_uploader("Upload your resume as a PDF", type=ALLOWED_FILE_TYPES)

resume_text = ""

if uploaded_file is not None:
    st.success(f"✅ File uploaded successfully: {uploaded_file.name}")
    with st.spinner("Extracting text from your resume..."):
        raw_text = extract_text_from_pdf(uploaded_file)
        resume_text = clean_text(raw_text)

    if resume_text.strip() == "":
        st.warning("We couldn't extract any text from this PDF. It might be a scanned image.")
    else:
        with st.expander("View extracted resume text"):
            st.text_area("Resume text:", resume_text, height=200)
else:
    st.info("Please upload a PDF resume to continue.")

st.divider()

# ---------- Step 2: Job Description(s) Input ----------
st.subheader("Step 2: Enter Job Description(s)")
st.caption("You can compare against multiple jobs by separating them with a line: ---")

jd_raw_text = st.text_area(
    "Paste one or more job descriptions here",
    height=250,
    placeholder="Paste JD 1 here...\n\n---\n\nPaste JD 2 here (optional)..."
)

# Split multiple JDs using "---" as a separator
job_descriptions = []
if jd_raw_text.strip() != "":
    raw_parts = jd_raw_text.split("---")
    for part in raw_parts:
        cleaned = clean_jd_text(part)
        if cleaned.strip() != "":
            job_descriptions.append(cleaned)

    st.success(f"✅ {len(job_descriptions)} job description(s) received.")
else:
    st.info("Please paste at least one job description to continue.")

st.divider()

# ---------- Step 3: Analysis for Each JD ----------
if resume_text.strip() != "" and len(job_descriptions) > 0:

    results = []

    for idx, jd_text in enumerate(job_descriptions):
        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)
        matching_skills, missing_skills = compare_skills(resume_skills, jd_skills)

        match_percentage = calculate_match_percentage(resume_text, jd_text)
        ats_score = calculate_ats_score(matching_skills, jd_skills)
        edu_score, edu_explanation = calculate_education_match(resume_text, jd_text)
        exp_score, exp_explanation = calculate_experience_match(resume_text, jd_text)
        proj_score, proj_explanation = calculate_project_relevance(resume_text, jd_skills)

        results.append({
            "index": idx + 1,
            "jd_text": jd_text,
            "match_percentage": match_percentage,
            "ats_score": ats_score,
            "matching_skills": matching_skills,
            "missing_skills": missing_skills,
            "edu_score": edu_score,
            "edu_explanation": edu_explanation,
            "exp_score": exp_score,
            "exp_explanation": exp_explanation,
            "proj_score": proj_score,
            "proj_explanation": proj_explanation,
        })

    # ---------- Multi-JD Ranking (only shown if more than 1 JD) ----------
    if len(results) > 1:
        st.subheader("Job Match Ranking")
        sorted_results = sorted(results, key=lambda r: r["match_percentage"], reverse=True)
        for r in sorted_results:
            st.write(f"**Job {r['index']}** — {r['match_percentage']}% Match")
        st.divider()

    # ---------- Detailed Section for Each JD ----------
    for r in results:
        st.subheader(f"Job {r['index']} — Detailed Analysis")

        score_col1, score_col2 = st.columns(2)
        with score_col1:
            st.metric(label="Job Match Percentage", value=f"{r['match_percentage']}%")
        with score_col2:
            st.metric(label="ATS Score (Skill-Based)", value=f"{r['ats_score']}%")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**✅ Matching Skills**")
            if r["matching_skills"]:
                for skill in r["matching_skills"]:
                    st.write(f"- {skill}")
            else:
                st.write("No matching skills found.")
        with col2:
            st.markdown("**❌ Missing Skills**")
            if r["missing_skills"]:
                for skill in r["missing_skills"]:
                    st.write(f"- {skill}")
            else:
                st.write("No missing skills — great match!")

        sub_col1, sub_col2, sub_col3 = st.columns(3)
        with sub_col1:
            st.metric(label="Education Match", value=f"{r['edu_score']}%")
        with sub_col2:
            st.metric(label="Experience Match", value=f"{r['exp_score']}%")
        with sub_col3:
            st.metric(label="Project Relevance", value=f"{r['proj_score']}%")

        with st.expander(f"Why these sub-scores? (Job {r['index']})"):
            st.write(f"**Education:** {r['edu_explanation']}")
            st.write(f"**Experience:** {r['exp_explanation']}")
            st.write(f"**Projects:** {r['proj_explanation']}")

        if st.button(f"Generate AI Analysis for Job {r['index']}", key=f"ai_btn_{r['index']}"):
            with st.spinner("Analyzing your resume with AI..."):
                try:
                    ai_result = get_ai_analysis(resume_text, r["jd_text"])
                    st.markdown(ai_result)
                except Exception as e:
                    st.error(f"Something went wrong while contacting the AI: {e}")

        st.divider()

else:
    st.info("Upload a resume and enter at least one job description above to see your match analysis.")