# 📄 Resume Analyzer AI — Claude Powered

<div align="center">

![Resume Analyzer](https://img.shields.io/badge/Resume%20Analyzer-AI%20Powered-00e5a0?style=for-the-badge&logo=python&logoColor=white)

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35-FF4B4B?style=flat-square&logo=streamlit)](https://streamlit.io)
[![Claude](https://img.shields.io/badge/Claude-Sonnet-orange?style=flat-square)](https://anthropic.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

**Upload resume + paste job description → Get AI match score, skill gap analysis & personalized suggestions**

</div>

---

## 🧩 Problem Statement

Job seekers often apply blindly without knowing how well their resume matches a job description. This tool solves that by **automatically analyzing resume-job fit**, identifying missing skills, and providing a **personalized 30-day improvement plan** — powered by Claude AI.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📤 **PDF Resume Parsing** | Extracts text from any PDF resume using pdfplumber |
| 🎯 **Match Score** | Calculates % match between resume & job description |
| ✅ **Skills Found** | Shows which required skills you already have |
| ❌ **Skills Missing** | Highlights exactly what skills to learn |
| 🤖 **AI Suggestions** | Claude generates personalized improvement plan |
| 📥 **Download Report** | Save full analysis as text file |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Streamlit |
| **AI Model** | Anthropic Claude (claude-sonnet-4) |
| **PDF Parsing** | pdfplumber |
| **NLP** | Keyword extraction + regex matching |
| **Language** | Python 3.11 |

---

## 📁 Project Structure

```
resume-analyzer/
├── app.py                      # 🎨 Main Streamlit app
├── requirements.txt            # 📦 Dependencies
├── .env.example                # 🔑 API key template
├── .gitignore
├── LICENSE
├── README.md
└── utils/
    ├── resume_parser.py        # 📄 PDF text + skill extractor
    └── analyzer.py             # 🤖 Score calc + Claude AI
```

---

## ⚡ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/gaurav837/resume-analyzer.git
cd resume-analyzer
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup .env file
```bash
copy .env.example .env      # Windows
cp .env.example .env        # Mac/Linux
```
Edit `.env`:
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxx
```

### 5. Run the app
```bash
streamlit run app.py
```
Open **http://localhost:8501** 🎉

---

## 📊 Sample Terminal Output

```
$ streamlit run app.py

  You can now view your Streamlit app in your browser.
  Local URL: http://localhost:8501

[INFO] Resume uploaded: gaurav_resume.pdf
[INFO] Extracting text... 847 words found
[INFO] Extracting skills from resume...
[INFO] Extracting skills from job description...
[INFO] Running match analysis...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  RESUME ANALYSIS RESULTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Role          : Data Scientist
  Match Score   : 68% ⚡ Good Potential
  Skills Found  : 11 / 16
  Skills Missing: 5
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ✅ FOUND SKILLS:
  python, pandas, numpy, scikit-learn, sql,
  matplotlib, git, jupyter, statistics,
  machine learning, docker

  ❌ MISSING SKILLS:
  pytorch, mlflow, aws, airflow, spark

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  🤖 AI SUGGESTIONS (Claude):

  OVERALL ASSESSMENT:
  Strong foundation in core DS skills. 
  Gap mainly in MLOps tools (mlflow, airflow).

  SKILL GAPS & HOW TO FIX:
  • pytorch    → Fast.ai course (2 weeks)
  • mlflow     → Add to Stock Intelligence project
  • aws        → AWS Free Tier + Cloud Practitioner
  • airflow    → Build a data pipeline project
  • spark      → PySpark tutorial on Databricks

  ACTION PLAN (30 Days):
  Week 1: PyTorch basics + mini project
  Week 2: MLflow tracking in existing projects
  Week 3: AWS EC2 deployment
  Week 4: Polish GitHub + apply to 10 roles

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 🎓 Key Learnings

- **PDF parsing** with pdfplumber — handling multi-page resumes
- **Keyword extraction** using regex pattern matching at scale
- **Cosine-style matching** — calculating resume-to-JD skill overlap
- **Prompt engineering** — crafting detailed AI coaching prompts
- **Streamlit file uploader** — handling binary PDF files in memory
- **Report generation** — creating downloadable text reports

---

## 🤝 Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-gaurav837-0A66C2?style=flat-square&logo=linkedin)](https://linkedin.com/in/gaurav837)
[![GitHub](https://img.shields.io/badge/GitHub-gaurav837-181717?style=flat-square&logo=github)](https://github.com/gaurav837)

---

⭐ **Star this repo if it helped you!**
