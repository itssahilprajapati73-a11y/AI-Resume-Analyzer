
import re

# Skills organized by category
SKILL_CATEGORIES = {
    "Programming Languages": [
        "python", "java", "c++", "javascript", "c"
    ],
    "Web Development": [
        "html", "css", "react", "flask", "django",
        "streamlit", "node.js"
    ],
    "Data Science & Machine Learning": [
        "machine learning", "deep learning",
        "data science", "pandas", "numpy",
        "scikit-learn", "tensorflow", "pytorch",
        "data analysis", "natural language processing"
    ],
    "Database": [
        "sql", "mysql", "postgresql", "mongodb"
    ],
    "Tools & Platforms": [
        "git", "github", "docker", "aws",
        "excel", "power bi", "tableau"
    ]
}

# Combined skills list
SKILLS = [
    skill
    for category_skills in SKILL_CATEGORIES.values()
    for skill in category_skills
]


def extract_skills(text):
    """Extract technical skills from resume or job description."""

    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def extract_categorized_skills(text):
    """Extract skills category-wise."""

    categorized_skills = {}

    for category, skills in SKILL_CATEGORIES.items():
        found = []

        for skill in skills:
            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, text.lower()):
                found.append(skill)

        if found:
            categorized_skills[category] = found

    return categorized_skills


def calculate_match(resume_text, job_description):
    """Calculate resume and job description skill match."""

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    if not job_skills:
        return resume_skills, [], 0

    matched = sorted(set(resume_skills) & set(job_skills))
    missing = sorted(set(job_skills) - set(resume_skills))

    score = (len(matched) / len(job_skills)) * 100

    return resume_skills, missing, round(score, 2)


def analyze_job_keywords(resume_text, job_description):
    """Analyze important keywords from the job description."""

    resume_words = set(re.findall(
        r"\b[a-zA-Z][a-zA-Z0-9+#.-]*\b",
        resume_text.lower()
    ))

    job_words = re.findall(
        r"\b[a-zA-Z][a-zA-Z0-9+#.-]*\b",
        job_description.lower()
    )

    # Remove common words
    stop_words = {
        "the", "and", "for", "with", "are", "you",
        "your", "this", "that", "from", "will",
        "have", "has", "our", "job", "role",
        "work", "who", "what", "all", "can"
    }

    keywords = sorted({
        word for word in job_words
        if word not in stop_words and len(word) > 2
    })

    matched_keywords = [
        word for word in keywords if word in resume_words
    ]

    missing_keywords = [
        word for word in keywords if word not in resume_words
    ]

    if not keywords:
        keyword_score = 0
    else:
        keyword_score = round(
            len(matched_keywords) / len(keywords) * 100, 2
        )

    return matched_keywords, missing_keywords, keyword_score


def calculate_resume_quality(text):
    """Calculate a basic rule-based resume quality score."""

    score = 0
    feedback = []

    text = text.lower()

    # Contact Information
    if re.search(r"\b[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b", text):
        score += 15
    else:
        feedback.append("Add a valid email address.")

    # Phone Number
    if re.search(r"\b[6-9]\d{9}\b", text):
        score += 15
    else:
        feedback.append("Add your phone number.")

    # Education
    education_keywords = [
        "b.tech", "btech", "bca", "mca",
        "bachelor", "master", "diploma",
        "10th", "12th", "b.e", "m.tech"
    ]

    if any(word in text for word in education_keywords):
        score += 20
    else:
        feedback.append("Add your education details.")

    # Technical Skills
    if extract_skills(text):
        score += 20
    else:
        feedback.append("Add your technical skills.")

    # Experience / Projects
    experience_keywords = [
        "experience", "internship",
        "project", "work experience"
    ]

    if any(word in text for word in experience_keywords):
        score += 20
    else:
        feedback.append("Add projects or experience.")

    # Professional Summary
    if "objective" in text or "summary" in text or "profile" in text:
        score += 10
    else:
        feedback.append("Add a professional summary.")

    return score, feedback
