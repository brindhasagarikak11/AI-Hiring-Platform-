import streamlit as st
import pandas as pd

from utils.parser import extract_resume_text, extract_resume_details
from utils.matcher import calculate_match_score
from utils.ranking import rank_candidates
from utils.interview_generator import generate_questions
from utils.explainability import explain_score

st.set_page_config(page_title="AI Hiring Platform", layout="wide")

st.title("AI Campus Hiring Intelligence Platform")

uploaded_files = st.file_uploader(
    "Upload Resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

job_description = st.text_area("Paste Job Description")

candidates = []

if uploaded_files and job_description:

    for file in uploaded_files:

        text = extract_resume_text(file)

        details = extract_resume_details(text)

        score, missing_skills = calculate_match_score(
            text,
            job_description
        )

        details["score"] = score
        details["missing_skills"] = missing_skills

        candidates.append(details)

    ranked = rank_candidates(candidates)

    st.subheader("Candidate Rankings")

    df = pd.DataFrame(ranked)

    st.dataframe(df)

    st.subheader("Top Candidate Insights")

    top_candidate = ranked[0]

    explanation = explain_score(top_candidate)

    st.success(explanation)

    st.subheader("Interview Questions")

    questions = generate_questions(
        top_candidate,
        job_description
    )

    for q in questions:
        st.write("- ", q)