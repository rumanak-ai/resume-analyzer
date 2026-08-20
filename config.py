"""
config.py
Stores project-wide constants and settings.
Keeping these in one place means we never hardcode
values across multiple files.
"""

import os
from dotenv import load_dotenv

load_dotenv()  # reads variables from a .env file if it exists

# App metadata
APP_TITLE = "AI Resume & Job Match Assistant"
APP_DESCRIPTION = "Upload your resume and a job description to see how well you match."

# File upload settings
ALLOWED_FILE_TYPES = ["pdf"]
MAX_FILE_SIZE_MB = 5

# Gemini API key (loaded from .env file)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")