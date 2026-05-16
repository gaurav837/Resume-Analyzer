import streamlit as st
import anthropic
import os
import json
import re
from dotenv import load_dotenv
from utils.resume_parser import extract_text_from_pdf, extract_skills
from utils.analyzer import calculate_match_score, find_missing_skills, get_ai_suggestions

load_dotenv()

st.set_page_config(page_title="Resume Analyzer AI", page_icon="📄", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Space+Mono&display=swap');
html, body, [class*="css"] { font-family:'Inter',sans-serif; background:#0a0d14; color:#e2e8f0; }
.stApp { background:#0a0d14; }
.title-main { font-family:'Space Mono',monospace; font-size:2rem; color:#00e5a0; font-weight:700; }
.score-ring { text-align:center; padding:30px; }
.score-num { font-family:'Space Mono',monospace; font-size:3.5rem; font-weight:700; }
.card {
    background:#0e1220; border:1px solid #1e2d4a;
    border-radius:14px; padding:20px; margin:8px 0;
}
.skill-found {
    display:inline-block; background:#0a2a1e; color:#00e5a0;
    border:1px solid #00e5a0; border-radius:50px;
    padding:4px 14px; margin:4px; font-size:0.8rem;
    font-family:'Space Mono',monospace;
}
.skill-missing {
    display:inline-block; background:#2a0a14; color:#ff4d6d;
    border:1px solid #ff4d6d; border-radius:50px;
    padding:4px 14px; margin:4px; font-size:0.8rem;
    font-family:'Space Mono',monospace;
}
.ai-box {
    background:linear-gradient(135deg,#0e1f38,#0e1220);
    border:1px solid #0ea5e9; border-radius:14px;
    padding:22px; line-height:1.8; color:#b0c4d8;
    white-space:pre-wrap;
}
.section-title {
    font-size:0.7rem; text-transform:uppercase;
    letter-spacing:2px; color:#64748b; margin-bottom:12px;
}
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────
st.markdown('<div class="title-main">📄 Resume Analyzer AI</div>', unsafe_allow_html=True)
st.caption("Upload your resume + paste job description → Get AI-powered match analysis")
st.divider()

# ── Sidebar ───────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 📋 How It Works")
    st.markdown("""
    1. 📤 Upload your **Resume (PDF)**
    2. 📝 Paste the **Job Description**
    3. 🎯 Select **Job Role**
    4. 🚀 Click **Analyze**
    5. 🤖 Get AI suggestions!
    """)
    st.divider()
    st.markdown("### 🎯 Supported Roles")
    for role in ["Data Scientist","ML Engineer","Data Analyst","AI Engineer","Backend Developer"]:
        st.markdown(f"• {role}")

# ── Main Layout ───────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📤 Upload Resume (PDF)")
    resume_file = st.file_uploader("", type=["pdf"], label_visibility="collapsed")

with col2:
    st.markdown("#### 📝 Paste Job Description")
    job_desc = st.text_area("", height=200, placeholder="Paste the full job description here...", label_visibility="collapsed")

col3, col4 = st.columns([2,1])
with col3:
    job_role = st.selectbox("🎯 Target Role", ["Data Scientist","ML Engineer","Data Analyst","AI Engineer","Backend Developer"])
with col4:
    st.markdown("<br>", unsafe_allow_html=True)
    analyze_btn = st.button("🚀 Analyze Resume", use_container_width=True)

st.divider()

# ── Analysis ──────────────────────────────────────────────
if analyze_btn:
    if not resume_file:
        st.error("❌ Please upload your resume PDF!")
        st.stop()
    if not job_desc.strip():
        st.error("❌ Please paste the job description!")
        st.stop()

    with st.spinner("🔍 Analyzing your resume..."):
        # Extract resume text
        resume_text = extract_text_from_pdf(resume_file)
        
        # Extract skills
        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_desc)
        
        # Score
        score = calculate_match_score(resume_skills, job_skills)
        found = [s for s in job_skills if s in resume_skills]
        missing = find_missing_skills(resume_skills, job_skills)
        
        # AI Suggestions
        suggestions = get_ai_suggestions(resume_text, job_desc, job_role, score, found, missing)

    # ── Results ───────────────────────────────────────────
    r1, r2, r3, r4 = st.columns(4)

    # Score color
    color = "#00e5a0" if score >= 70 else "#ffd166" if score >= 40 else "#ff4d6d"
    verdict = "Strong Match! 🎉" if score >= 70 else "Good Potential 💪" if score >= 40 else "Needs Work 📚"

    r1.markdown(f"""
    <div class="card" style="text-align:center">
        <div class="section-title">Match Score</div>
        <div class="score-num" style="color:{color}">{score}%</div>
        <div style="color:{color}; font-size:0.85rem; margin-top:4px">{verdict}</div>
    </div>""", unsafe_allow_html=True)

    r2.markdown(f"""
    <div class="card" style="text-align:center">
        <div class="section-title">Skills Found</div>
        <div class="score-num" style="color:#00e5a0">{len(found)}</div>
        <div style="color:#64748b; font-size:0.85rem">out of {len(job_skills)} required</div>
    </div>""", unsafe_allow_html=True)

    r3.markdown(f"""
    <div class="card" style="text-align:center">
        <div class="section-title">Skills Missing</div>
        <div class="score-num" style="color:#ff4d6d">{len(missing)}</div>
        <div style="color:#64748b; font-size:0.85rem">to learn & add</div>
    </div>""", unsafe_allow_html=True)

    r4.markdown(f"""
    <div class="card" style="text-align:center">
        <div class="section-title">Resume Words</div>
        <div class="score-num" style="color:#0ea5e9">{len(resume_text.split())}</div>
        <div style="color:#64748b; font-size:0.85rem">total words</div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Skills columns
    sc1, sc2 = st.columns(2)

    with sc1:
        st.markdown('<div class="section-title">✅ Skills Found in Your Resume</div>', unsafe_allow_html=True)
        st.markdown('<div class="card">' + "".join([f'<span class="skill-found">{s}</span>' for s in found]) + (f'<span style="color:#64748b;font-size:0.8rem"> — No matching skills found</span>' if not found else "") + '</div>', unsafe_allow_html=True)

    with sc2:
        st.markdown('<div class="section-title">❌ Missing Skills — Learn These!</div>', unsafe_allow_html=True)
        st.markdown('<div class="card">' + "".join([f'<span class="skill-missing">{s}</span>' for s in missing]) + (f'<span style="color:#64748b;font-size:0.8rem"> — No missing skills!</span>' if not missing else "") + '</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # AI Suggestions
    st.markdown("#### 🤖 AI-Powered Suggestions (Claude)")
    st.markdown(f'<div class="ai-box">{suggestions}</div>', unsafe_allow_html=True)

    # Download Report
    st.markdown("<br>", unsafe_allow_html=True)
    report = f"""RESUME ANALYSIS REPORT
=======================
Role: {job_role}
Match Score: {score}%
Verdict: {verdict}

SKILLS FOUND ({len(found)}):
{', '.join(found) if found else 'None'}

SKILLS MISSING ({len(missing)}):
{', '.join(missing) if missing else 'None'}

AI SUGGESTIONS:
{suggestions}
"""
    st.download_button("📥 Download Report", report, file_name="resume_analysis.txt", mime="text/plain")

else:
    st.info("👆 Upload your resume and paste a job description to get started!")
