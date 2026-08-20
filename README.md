# 🚀 AI Resume & Job Match Assistant

An AI-powered Streamlit web app that analyzes how well a resume matches a job description — giving an ATS-style score, skill-gap analysis, and AI-generated improvement suggestions.

## ✨ Features

- 📄 PDF resume upload with text extraction
- 📝 Job description input (supports multiple JDs for comparison)
- 🎯 Job Match Percentage (TF-IDF + Cosine Similarity)
- ✅ ATS Score based on skill matching
- 🔍 Matching & Missing Skills detection
- 🎓 Education Match analysis
- 💼 Experience Match analysis
- 📊 Project Relevance scoring
- 🏆 Multi-job ranking (compare against multiple job descriptions at once)
- 🤖 AI-powered Strengths, Weaknesses & Improvement Suggestions (Google Gemini)

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **PDF Parsing:** pdfplumber
- **NLP/Matching:** scikit-learn (TF-IDF, Cosine Similarity)
- **AI Analysis:** Google Gemini API
- **Language:** Python

## 📁 Project Structure
resume-analyzer/
├── app.py # Streamlit UI
├── resume_parser.py # PDF text extraction
├── jd_parser.py # Job description cleaning
├── skill_extractor.py # Skill extraction & comparison
├── scoring.py # ATS score, match %, sub-scores
├── llm_engine.py # Gemini AI integration
├── config.py # App configuration
├── data/skills_database.json # Master skills list
└── requirements.txt

## ⚙️ Setup & Installation

1. Clone this repository
```bash
git clone <your-repo-url>
cd resume-analyzer
```

2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Add your Gemini API key
- Copy `.env.example` to `.env`
- Add your key: `GEMINI_API_KEY=your_key_here`
- Get a free key at [Google AI Studio](https://aistudio.google.com)

5. Run the app
```bash
streamlit run app.py
```

## 📌 How It Works

1. Upload a resume PDF
2. Paste one or more job descriptions
3. The app extracts and cleans text using pdfplumber and NLP
4. Skills are matched using a rule-based skills database
5. Match percentage is calculated using TF-IDF + Cosine Similarity
6. Google Gemini analyzes the resume-JD pair for qualitative insights

## 👩‍💻 Author

Built by Rumana as a portfolio project for BCA (Artificial Intelligence).