
import re

SKILLS = [
    "python",
    "java",
    "c++",
    "machine learning",
    "deep learning",
    "data science",
    "sql",
    "mysql",
    "html",
    "css",
    "javascript",
    "react",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "flask",
    "django",
    "streamlit",
    "git",
    "github"
]


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def calculate_match(resume_text, job_description):

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    if not job_skills:
        return resume_skills, [], 0

    matched = list(set(resume_skills) & set(job_skills))
    missing = list(set(job_skills) - set(resume_skills))

    score = (len(matched) / len(job_skills)) * 100

    return resume_skills, missing, round(score, 2)


def calculate_resume_quality(text):

    score = 0
    feedback = []

    text = text.lower()

    # Contact Information
    if "@" in text:
        score += 15
    else:
        feedback.append("Add your email address.")

    # Phone Number
    import re

    if re.search(r'\b[6-9]\d{9}\b', text):
        score += 15
    else:
        feedback.append("Add your phone number.")

    # Education
    education_keywords = [
        "b.tech", "btech", "bca", "mca",
        "bachelor", "master", "diploma",
        "10th", "12th"
    ]

    if any(word in text for word in education_keywords):
        score += 20
    else:
        feedback.append("Add your education details.")

    # Skills
    skill_keywords = [
        "python", "java", "sql", "html",
        "css", "javascript", "machine learning",
        "data science"
    ]

    if any(word in text for word in skill_keywords):
        score += 20
    else:
        feedback.append("Add your technical skills.")

    # Experience / Projects
    experience_keywords = [
        "experience", "internship",
        "project", "work"
    ]

    if any(word in text for word in experience_keywords):
        score += 20
    else:
        feedback.append("Add projects or experience.")

    # Summary
    if "objective" in text or "summary" in text:
        score += 10
    else:
        feedback.append("Add a professional summary.")

    return score, feedback
