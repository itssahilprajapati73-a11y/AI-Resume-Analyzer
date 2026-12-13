
import streamlit as st

from resume_parser import extract_text_from_pdf
from analyzer import calculate_match

from utils import (
    clean_text,
    extract_contact_details,
    extract_education,
    extract_experience,
    generate_report
)


# ---------------------------------
# Resume Quality Analysis
# ---------------------------------

def calculate_resume_quality(text):

    score = 0
    feedback = []

    checks = [
        ("Email address", "email"),
        ("Phone number", "phone"),
        ("Education details", "education"),
        ("Skills section", "skills"),
        ("Experience or Projects", "experience"),
        ("Summary or Objective", "summary")
    ]

    patterns = {
        "email": r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b",
        "phone": r"\b[6-9]\d{9}\b",
        "education": r"\b(b\.?tech|btech|bca|mca|bachelor|master|education|degree)\b",
        "skills": r"\b(skills|python|java|sql|html|css|machine learning)\b",
        "experience": r"\b(experience|internship|project|work experience|fresher)\b",
        "summary": r"\b(summary|objective|profile)\b"
    }

    for label, key in checks:

        if __import__("re").search(patterns[key], text, __import__("re").IGNORECASE):
            score += 100 / len(checks)
        else:
            feedback.append(f"Add or improve your {label} section.")

    return round(score), feedback


# ---------------------------------
# Streamlit Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ---------------------------------
# Main Heading
# ---------------------------------

st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume and compare it with a job description "
    "to analyze your skills and resume quality."
)

st.divider()


# ---------------------------------
# Resume Upload
# ---------------------------------

st.subheader("📤 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your Resume PDF",
    type=["pdf"]
)


# ---------------------------------
# Job Description
# ---------------------------------

st.subheader("💼 Job Description")

job_description = st.text_area(
    "Paste Job Description Here",
    height=180,
    placeholder="Paste the job description here..."
)


# ---------------------------------
# Analyze Button
# ---------------------------------

if st.button("🔍 Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload your resume PDF.")

    elif not job_description.strip():
        st.warning("Please enter a Job Description.")

    else:

        with st.spinner("Analyzing your Resume..."):

            # Extract PDF Text
            resume_text = extract_text_from_pdf(uploaded_file)

            if not resume_text or not isinstance(resume_text, str):
                st.error("Unable to extract text from this PDF.")
                st.stop()

            resume_text = clean_text(resume_text)

            # Contact Details
            contact = extract_contact_details(resume_text)

            # Education
            education = extract_education(resume_text)

            # Experience
            experience = extract_experience(resume_text)

            # Job Match Analysis
            resume_skills, missing, score = calculate_match(
                resume_text,
                job_description
            )

            # Resume Quality Score
            quality_score, feedback = calculate_resume_quality(
                resume_text
            )

        st.success("Resume Analysis Completed Successfully!")

        st.divider()

        # ---------------------------------
        # Match Score and Quality Score
        # ---------------------------------

        st.header("📊 Resume Analysis Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Job Match Score", f"{score}%")
            st.progress(max(0, min(100, int(score))) / 100)

        with col2:
            st.metric("Resume Quality Score", f"{quality_score}/100")
            st.progress(quality_score / 100)

        st.divider()

        # ---------------------------------
        # Contact Details
        # ---------------------------------

        st.subheader("👤 Candidate Contact Details")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Email:**", contact[0])

        with col2:
            st.write("**Phone:**", contact[1])

        st.divider()

        # ---------------------------------
        # Education
        # ---------------------------------

        st.subheader("🎓 Education Details")

        if education:
            for item in education:
                st.write("✅", item)
        else:
            st.write("No education details found.")

        st.divider()

        # ---------------------------------
        # Experience
        # ---------------------------------

        st.subheader("💼 Experience Details")

        if experience:
            for item in experience:
                st.write("✅", item)
        else:
            st.write("No experience details found.")

        st.divider()

        # ---------------------------------
        # Skills Found
        # ---------------------------------

        st.subheader("✅ Skills Found")

        if resume_skills:
            st.write(", ".join(resume_skills))
        else:
            st.write("No matching skills found.")

        st.divider()

        # ---------------------------------
        # Missing Skills
        # ---------------------------------

        st.subheader("⚠️ Missing Skills")

        if missing:
            st.write(", ".join(missing))
        else:
            st.write("No missing skills found.")

        st.divider()

        # ---------------------------------
        # Resume Improvement Suggestions
        # ---------------------------------

        st.subheader("💡 Resume Improvement Suggestions")

        if feedback:
            for item in feedback:
                st.write("📌", item)
        else:
            st.write("Your resume contains all checked sections.")

        st.divider()

        # ---------------------------------
        # PDF Report Generation
        # ---------------------------------

        st.subheader("📥 Download Your Analysis Report")

        try:

            pdf_report = generate_report(
                contact,
                education,
                experience,
                resume_skills,
                missing,
                score,
                quality_score,
                feedback
            )

            st.download_button(
                label="📥 Download Analysis Report",
                data=pdf_report,
                file_name="Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )

        except Exception as e:
            st.error(f"PDF Report Error: {e}")


# ---------------------------------
# Footer
# ---------------------------------

st.divider()

st.caption("Resume Analyzer | Python + Streamlit Project")
