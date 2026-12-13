
import re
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


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DARK THEME CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #111C30;
    border-right: 1px solid #26344D;
}

[data-testid="stHeader"] {
    background-color: #0B1120;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label, span {
    color: #CBD5E1;
}

.hero {
    background: linear-gradient(135deg, #172B4D, #123C69);
    padding: 30px;
    border-radius: 16px;
    border: 1px solid #29466D;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 32px;
    margin-bottom: 8px;
}

.hero p {
    color: #C7D8EF;
    font-size: 15px;
}

.metric-card {
    background: #16243A;
    border: 1px solid #293B56;
    padding: 22px;
    border-radius: 14px;
    min-height: 115px;
}

.metric-label {
    color: #9FB3CC;
    font-size: 14px;
}

.metric-value {
    color: #60A5FA;
    font-size: 30px;
    font-weight: bold;
    margin-top: 8px;
}

.section-card {
    background: #142137;
    border: 1px solid #293B56;
    padding: 20px;
    border-radius: 14px;
    margin-bottom: 15px;
}

.stButton > button {
    background: linear-gradient(90deg, #2563EB, #0EA5E9);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 600;
    width: 100%;
}

.stButton > button:hover {
    background: #1D4ED8;
    color: white;
    border: none;
}

.stDownloadButton > button {
    background: #059669;
    color: white;
    border: none;
    border-radius: 9px;
    width: 100%;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background: #047857;
    color: white;
}

.stTextArea textarea {
    background-color: #17243A;
    color: white;
    border: 1px solid #334766;
}

[data-testid="stFileUploader"] {
    background-color: #142137;
    border: 1px dashed #456080;
    border-radius: 12px;
    padding: 15px;
}

hr {
    border-color: #293B56;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# RESUME QUALITY ANALYSIS
# ==========================================

def calculate_resume_quality(text):

    score = 0
    feedback = []

    patterns = {
        "Email address": r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b",
        "Phone number": r"\b[6-9]\d{9}\b",
        "Education details": r"\b(b\.?\s*tech|btech|bca|mca|bachelor|master|education|degree)\b",
        "Skills section": r"\b(skills|python|java|sql|html|css|machine learning)\b",
        "Experience or Projects": r"\b(experience|internship|project|work experience|fresher)\b",
        "Summary or Objective": r"\b(summary|objective|profile)\b"
    }

    total = len(patterns)

    for label, pattern in patterns.items():

        if re.search(pattern, text, re.IGNORECASE):
            score += 1
        else:
            feedback.append(
                f"Add or improve your {label} section."
            )

    quality_score = round((score / total) * 100)

    return quality_score, feedback


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# 📄 Resume AI")

    st.caption("SMART RESUME ANALYSIS")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📊 How It Works",
            "ℹ️ About Project"
        ]
    )

    st.divider()

    st.markdown("### Project Information")

    st.write("🐍 Python")
    st.write("⚡ Streamlit")
    st.write("📄 PDF Analysis")

    st.divider()

    st.caption("AI Resume Analyzer | 2026")


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>AI Resume Analyzer 🚀</h1>
        <p>
        Analyze your resume, identify skills, compare job descriptions
        and improve your resume quality.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📤 Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"]
    )

    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the Job Description",
        height=160,
        placeholder="Paste the job description here..."
    )

    analyze_button = st.button(
        "🔍 Analyze My Resume",
        type="primary"
    )

    if analyze_button:

        if uploaded_file is None:

            st.warning("Please upload your resume PDF.")

        elif not job_description.strip():

            st.warning("Please enter a Job Description.")

        else:

            with st.spinner("Analyzing your resume..."):

                resume_text = extract_text_from_pdf(uploaded_file)

                if not isinstance(resume_text, str) or not resume_text.strip():

                    st.error("Unable to extract text from this PDF.")

                else:

                    resume_text = clean_text(resume_text)

                    contact = extract_contact_details(resume_text)

                    education = extract_education(resume_text)

                    experience = extract_experience(resume_text)

                    resume_skills, missing, score = calculate_match(
                        resume_text,
                        job_description
                    )

                    quality_score, feedback = calculate_resume_quality(
                        resume_text
                    )

                    # Store results in session state

                    st.session_state["analysis"] = {
                        "contact": contact,
                        "education": education,
                        "experience": experience,
                        "skills": resume_skills,
                        "missing": missing,
                        "score": score,
                        "quality_score": quality_score,
                        "feedback": feedback
                    }

                    st.session_state["analysis_done"] = True

    # ======================================
    # DISPLAY ANALYSIS RESULTS
    # ======================================

    if st.session_state.get("analysis_done", False):

        result = st.session_state["analysis"]

        st.divider()

        st.header("📊 Resume Performance")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Job Match Score</div>
                <div class="metric-value">{result['score']}%</div>
            </div>
            """, unsafe_allow_html=True)

            st.progress(
                max(0, min(100, int(result["score"]))) / 100
            )

        with col2:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Resume Quality Score</div>
                <div class="metric-value">{result['quality_score']}/100</div>
            </div>
            """, unsafe_allow_html=True)

            st.progress(result["quality_score"] / 100)

        st.divider()

        # CONTACT DETAILS

        st.header("👤 Candidate Details")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(
                f"**Email:** {result['contact'][0]}"
            )

        with col2:
            st.markdown(
                f"**Phone:** {result['contact'][1]}"
            )

        st.divider()

        # EDUCATION

        st.header("🎓 Education Details")

        for item in result["education"]:
            st.write("✅", item)

        st.divider()

        # EXPERIENCE

        st.header("💼 Experience Details")

        for item in result["experience"]:
            st.write("✅", item)

        st.divider()

        # SKILLS

        st.header("✅ Skills Found")

        if result["skills"]:

            st.write(", ".join(result["skills"]))

        else:

            st.info("No matching skills found.")

        st.divider()

        # MISSING SKILLS

        st.header("⚠️ Missing Skills")

        if result["missing"]:

            st.write(", ".join(result["missing"]))

        else:

            st.success("No missing skills found.")

        st.divider()

        # FEEDBACK

        st.header("💡 Resume Improvement Suggestions")

        if result["feedback"]:

            for item in result["feedback"]:
                st.write("📌", item)

        else:

            st.success("Your resume contains all checked sections.")

        st.divider()

        # PDF REPORT

        st.header("📥 Download Analysis Report")

        try:

            pdf_report = generate_report(
                result["contact"],
                result["education"],
                result["experience"],
                result["skills"],
                result["missing"],
                result["score"],
                result["quality_score"],
                result["feedback"]
            )

            st.download_button(
                label="📥 Download PDF Report",
                data=pdf_report,
                file_name="Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )

        except Exception as error:

            st.error(f"PDF Report Error: {error}")


# ==========================================
# HOW IT WORKS PAGE
# ==========================================

elif page == "📊 How It Works":

    st.title("📊 How Resume Analyzer Works")

    st.markdown("""
    ### Step 1: Upload Resume
    Upload your resume in PDF format.

    ### Step 2: Job Description
    Paste the job description for comparison.

    ### Step 3: Resume Parsing
    The application extracts text and candidate details.

    ### Step 4: Skills Analysis
    Skills are identified and compared with the job description.

    ### Step 5: Score Calculation
    The application calculates a job match score and a
    rule-based resume quality score.

    ### Step 6: PDF Report
    Download the generated analysis report.
    """)


# ==========================================
# ABOUT PROJECT PAGE
# ==========================================

elif page == "ℹ️ About Project":

    st.title("ℹ️ About AI Resume Analyzer")

    st.write("""
    AI Resume Analyzer is a Python-based web application
    designed to analyze resumes and compare candidate skills
    with job descriptions.

    The project uses PDF text extraction, keyword matching
    and rule-based analysis to provide useful resume insights.
    """)

    st.subheader("Technologies Used")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- PyPDF2")
    st.write("- Regular Expressions")
    st.write("- ReportLab")

    st.divider()

    st.caption("Developed as a Final Year Project.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Resume Analyzer | Built with Python and Streamlit"
)
