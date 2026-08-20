"""
llm_engine.py
Handles all communication with the Gemini LLM API.
This is the ONLY file in the project that talks to the AI model.
It takes resume text + JD text and returns strengths, weaknesses,
and improvement suggestions.
"""

import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)


def get_ai_analysis(resume_text, jd_text):
    """
    Sends the resume and job description to Gemini and asks for
    strengths, weaknesses, and improvement suggestions.
    Returns the AI's response as plain text.
    """
    model = genai.GenerativeModel("gemini-3.6-flash")

    prompt = f"""
You are an expert resume reviewer and career coach.

Compare the following RESUME against the JOB DESCRIPTION and give a clear,
honest analysis. Structure your response with these exact headings:

**Strengths**
(3-4 bullet points on what makes this resume strong for this specific role)

**Weaknesses**
(3-4 bullet points on what is missing or weak for this specific role)

**Improvement Suggestions**
(3-4 specific, actionable suggestions to improve the resume for this role)

Be specific to the resume and job description given. Do not give generic advice.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}
"""

    response = model.generate_content(prompt)
    return response.text