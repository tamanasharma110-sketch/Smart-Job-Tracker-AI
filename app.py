import streamlit as st
from resume_parser import extract_text
from job_matcher import match_jobs

st.set_page_config(page_title="AI Job Assistant", layout="wide")

st.title("🚀 AI Job Assistant (Resume + Cover Letter Tracker)")

# ---------------- RESUME UPLOAD ----------------
st.subheader("📄 Upload Resume")

resume_file = st.file_uploader("Upload your resume", type=["pdf", "docx"])

resume_text = ""

if resume_file:
    resume_text = extract_text(resume_file)

    st.text_area("Resume Content", resume_text, height=200)

# ---------------- COVER LETTER UPLOAD ----------------
st.subheader("📄 Upload Cover Letter")

cover_letter_file = st.file_uploader("Upload your cover letter", type=["pdf", "docx"], key="cover")

cover_letter_text = ""

if cover_letter_file:
    cover_letter_text = extract_text(cover_letter_file)

    st.text_area("Cover Letter Content", cover_letter_text, height=200)

# ---------------- JOB MATCHING ----------------
st.subheader("🔍 Job Matching")

job_list = [
    "Python Developer with AI and Machine Learning experience",
    "Frontend Developer with React and JavaScript skills",
    "Data Analyst with SQL and Excel expertise",
    "Backend Developer with Django and REST API experience",
    "Full Stack Developer with MERN stack knowledge"
]

if st.button("Find Matching Jobs"):
    if resume_text:
        matches = match_jobs(resume_text, job_list)

        for job, score in matches:
            st.write(f"**{job}** → Match Score: {round(score * 100, 2)}%")
    else:
        st.warning("Please upload your resume first!")