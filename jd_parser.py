"""
jd_parser.py
Handles cleaning the Job Description text entered by the user.
This file does NOT know anything about Streamlit or the UI —
it just takes raw text and returns clean text.
"""


def clean_jd_text(raw_text):
    """
    Cleans up the pasted job description text by removing
    extra blank lines and extra spaces.
    """
    lines = raw_text.split("\n")
    cleaned_lines = [line.strip() for line in lines if line.strip() != ""]
    cleaned_text = "\n".join(cleaned_lines)
    return cleaned_text