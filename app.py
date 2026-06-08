import streamlit as st
import pandas as pd
import plotly.express as px
import os

from src.pdf_processing.file_loader import FileLoader
from src.pdf_processing.text_cleaner import TextCleaner

from src.analysis.skill_extractor import SkillExtractor
from src.analysis.experience_parser import ExperienceParser
from src.analysis.resume_summarizer import ResumeSummarizer
from src.analysis.resume_scorer import ResumeScorer
from src.analysis.role_matcher import RoleMatcher

from src.recommendation.improvement_suggester import (
    ImprovementSuggester
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📄 AI Resume Analyzer & ATS Checker")

st.markdown("""
Upload your resume and get:

✅ ATS Score

✅ Skill Analysis

✅ Experience Analysis

✅ Job Role Matching

✅ Missing Skills Detection

✅ Resume Improvement Suggestions
""")

st.markdown("---")

# --------------------------------------------------
# TARGET ROLE
# --------------------------------------------------

selected_role = st.selectbox(
    "Select Target Job Role",
    list(RoleMatcher.ROLE_SKILLS.keys())
)

# --------------------------------------------------
# CREATE DATA FOLDER
# --------------------------------------------------

os.makedirs(
    "data/resumes",
    exist_ok=True
)

# --------------------------------------------------
# FILE UPLOADER
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "txt", "docx"]
)

# --------------------------------------------------
# PROCESS FILE
# --------------------------------------------------

if uploaded_file:

    save_path = os.path.join(
        "data/resumes",
        uploaded_file.name
    )

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("Resume uploaded successfully!")

    st.info(
        f"Uploaded File: {uploaded_file.name}"
    )

    # --------------------------------------------------
    # EXTRACT TEXT
    # --------------------------------------------------

    resume_text = FileLoader.extract_text(
        save_path
    )

    cleaned_text = TextCleaner.clean_text(
        resume_text
    )

    # --------------------------------------------------
    # ANALYSIS
    # --------------------------------------------------

    skills = SkillExtractor.extract_skills(
        cleaned_text
    )

    experience = (
        ExperienceParser.extract_experience(
            cleaned_text
        )
    )

    summary = (
        ResumeSummarizer.generate_summary(
            skills,
            experience
        )
    )

    score = (
        ResumeScorer.calculate_score(
            skills,
            experience,
            cleaned_text
        )
    )

    recommendations = (
        ImprovementSuggester.generate_recommendations(
            skills
        )
    )

    # --------------------------------------------------
    # ROLE MATCHING
    # --------------------------------------------------

    role_result = RoleMatcher.match_role(
        selected_role,
        skills
    )

    match_score = role_result["score"]
    matched_skills = role_result["matched"]
    missing_skills = role_result["missing"]

    # --------------------------------------------------
    # METRICS
    # --------------------------------------------------

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "ATS Score",
            f"{score}/100"
        )

    with col2:
        st.metric(
            "Skills Found",
            len(skills)
        )

    with col3:
        st.metric(
            "Experience",
            f"{experience['years']} Years"
        )

    with col4:
        st.metric(
            "Role Match",
            f"{match_score}%"
        )

    # --------------------------------------------------
    # ATS SCORE BAR
    # --------------------------------------------------

    st.subheader("📊 ATS Compatibility")

    st.progress(score / 100)

    st.write(
        f"Current ATS Score: {score}%"
    )

    # --------------------------------------------------
    # RESUME STRENGTH
    # --------------------------------------------------

    st.subheader(
        "🏆 Resume Strength"
    )

    if score >= 85:

        st.success(
            "Strong Resume"
        )

    elif score >= 65:

        st.warning(
            "Moderate Resume"
        )

    else:

        st.error(
            "Resume Needs Improvement"
        )

    # --------------------------------------------------
    # SUMMARY
    # --------------------------------------------------

    st.subheader(
        "📝 Resume Summary"
    )

    st.info(summary)

    # --------------------------------------------------
    # SKILLS
    # --------------------------------------------------

    st.subheader(
        "💡 Skills Detected"
    )

    if skills:

        st.write(
            ", ".join(skills)
        )

        skill_df = pd.DataFrame({
            "Skill": skills,
            "Count": [1] * len(skills)
        })

        fig = px.bar(
            skill_df,
            x="Skill",
            y="Count",
            title="Detected Skills"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.warning(
            "No skills detected."
        )

    # --------------------------------------------------
    # EXPERIENCE ANALYSIS
    # --------------------------------------------------

    st.subheader(
        "📈 Experience Analysis"
    )

    years = experience["years"]

    if years >= 5:
        level = "Senior"

    elif years >= 2:
        level = "Mid-Level"

    else:
        level = "Entry-Level"

    st.write(
        f"Experience: {years} Years"
    )

    st.info(
        f"Candidate Level: {level}"
    )

    # --------------------------------------------------
    # ROLE MATCHING
    # --------------------------------------------------

    st.subheader(
        "🎯 Job Role Analysis"
    )

    st.write(
        f"Target Role: {selected_role}"
    )

    st.success(
        f"Role Match Score: {match_score}%"
    )

    st.write(
        "### ✅ Matching Skills"
    )

    if matched_skills:

        st.write(
            ", ".join(
                matched_skills
            )
        )

    else:

        st.warning(
            "No matching skills found."
        )

    st.write(
        "### ❌ Missing Skills"
    )

    if missing_skills:

        for skill in missing_skills:
            st.error(skill)

    else:

        st.success(
            "All required skills detected."
        )

    # --------------------------------------------------
    # RECOMMENDATIONS
    # --------------------------------------------------

    st.subheader(
        "🚀 Improvement Suggestions"
    )

    for item in recommendations:

        st.write(
            f"• {item}"
        )

    # --------------------------------------------------
    # RESUME TEXT
    # --------------------------------------------------

    with st.expander(
        "View Extracted Resume Text"
    ):

        st.text_area(
            "",
            resume_text,
            height=300
        )