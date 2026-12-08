
import streamlit as st

from resume_parser import extract_resume_text
from jd_matcher import calculate_match_score

st.title("AI Resume Match Score")

st.write(
    "Upload your resume and paste a job description "
    "to calculate your matching score."
)

resume_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

jd_text = st.text_area(
    "Paste Job Description",
    height=250
)

if st.button("Calculate Match Score"):

    if resume_file is None or not jd_text.strip():
        st.warning("Please upload a resume and enter a job description.")

    else:
        with st.spinner("Analysing resume..."):

            resume_text = extract_resume_text(resume_file)

            score = calculate_match_score(
                resume_text,
                jd_text
            )

        st.subheader("Resume Matching Result")

        st.metric(
            "Matching Score",
            f"{score}%"
        )

        st.progress(min(score / 100, 1.0))
