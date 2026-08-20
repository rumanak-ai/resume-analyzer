"""
resume_parser.py
Handles extracting and cleaning text from an uploaded PDF resume.
This file does NOT know anything about Streamlit or the UI —
it just takes a PDF file and returns clean text.
"""

import pdfplumber


def extract_text_from_pdf(uploaded_file):
    """
    Takes an uploaded PDF file and returns its extracted text as a string.
    """
    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


def clean_text(raw_text):
    """
    Cleans up extracted text by removing extra blank lines
    and extra spaces, so it's easier to read and analyze later.
    """
    lines = raw_text.split("\n")
    cleaned_lines = [line.strip() for line in lines if line.strip() != ""]
    cleaned_text = "\n".join(cleaned_lines)
    return cleaned_text