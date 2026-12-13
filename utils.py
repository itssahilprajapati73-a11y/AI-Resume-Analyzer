
import re
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


# =====================================
# 1. CLEAN RESUME TEXT
# =====================================

def clean_text(text):

    if not text:
        return ""

    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# =====================================
# 2. EXTRACT CONTACT DETAILS
# =====================================

def extract_contact_details(text):

    email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    phone_pattern = r"(?:\+91[\s-]?)?[6-9]\d{9}"

    email_match = re.search(email_pattern, text)
    phone_match = re.search(phone_pattern, text)

    email = email_match.group(0) if email_match else "Not Found"
    phone = phone_match.group(0) if phone_match else "Not Found"

    return email, phone


# =====================================
# 3. EXTRACT EDUCATION
# =====================================


def extract_education(text):

    education_patterns = [
        ("B.Tech", r"\bB\s*\.?\s*Tech\b|\bBTech\b|Bachelor of Technology"),
        ("M.Tech", r"\bM\s*\.?\s*Tech\b|\bMTech\b|Master of Technology"),
        ("B.E", r"\bB\s*\.?\s*E\b|Bachelor of Engineering"),
        ("M.E", r"\bM\s*\.?\s*E\b|Master of Engineering"),
        ("BCA", r"\bBCA\b"),
        ("MCA", r"\bMCA\b"),
        ("MBA", r"\bMBA\b"),
        ("B.Sc", r"\bB\s*\.?\s*Sc\b"),
        ("M.Sc", r"\bM\s*\.?\s*Sc\b"),
        ("Diploma", r"\bDiploma\b"),
        ("12th", r"\b12th\b|Intermediate"),
        ("10th", r"\b10th\b|High School")
    ]

    found_education = []

    for degree, pattern in education_patterns:

        if re.search(pattern, text, re.IGNORECASE):
            found_education.append(degree)

    return found_education if found_education else ["Not Found"]


# =====================================
# 4. EXTRACT EXPERIENCE
# =====================================

def extract_experience(text):

    experience_keywords = [
        "internship",
        "intern",
        "work experience",
        "professional experience",
        "fresher",
        "software developer",
        "software engineer",
        "data analyst",
        "python developer",
        "machine learning engineer",
        "AI engineer",
        "project experience"
    ]

    found_experience = []

    for keyword in experience_keywords:

        if re.search(
            re.escape(keyword),
            text,
            re.IGNORECASE
        ):

            found_experience.append(keyword.title())

    return found_experience if found_experience else [
        "No Experience Details Found"
    ]


# =====================================
# 5. GENERATE PDF REPORT
# =====================================

def generate_report(
    contact,
    education,
    experience,
    skills,
    missing,
    match_score,
    quality_score,
    feedback
):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=20,
        textColor=colors.darkblue,
        alignment=1,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=13,
        textColor=colors.darkblue,
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = styles["Normal"]

    story = []

    # REPORT TITLE
    story.append(
        Paragraph("RESUME ANALYZER REPORT", title_style)
    )

    story.append(
        Paragraph("Resume Analysis Summary", heading_style)
    )

    story.append(Spacer(1, 12))

    # CONTACT DETAILS
    story.append(
        Paragraph("Candidate Contact Details", heading_style)
    )

    contact_data = [
        ["Email", str(contact[0])],
        ["Phone", str(contact[1])]
    ]

    contact_table = Table(
        contact_data,
        colWidths=[1.5 * inch, 4.5 * inch]
    )

    contact_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(contact_table)

    # EDUCATION
    story.append(
        Paragraph("Education Details", heading_style)
    )

    for item in education:
        story.append(
            Paragraph(f"- {item}", normal_style)
        )

    # EXPERIENCE
    story.append(
        Paragraph("Experience Details", heading_style)
    )

    for item in experience:
        story.append(
            Paragraph(f"- {item}", normal_style)
        )

    # SKILLS
    story.append(
        Paragraph("Skills Found", heading_style)
    )

    if skills:

        for skill in skills:
            story.append(
                Paragraph(f"- {skill}", normal_style)
            )

    else:
        story.append(
            Paragraph("No Skills Found", normal_style)
        )

    # MISSING SKILLS
    story.append(
        Paragraph("Missing Skills", heading_style)
    )

    if missing:

        for skill in missing:
            story.append(
                Paragraph(f"- {skill}", normal_style)
            )

    else:
        story.append(
            Paragraph("No Missing Skills", normal_style)
        )

    # SCORES
    story.append(
        Paragraph("Analysis Scores", heading_style)
    )

    score_data = [
        ["Resume Match Score", f"{match_score}%"],
        ["Resume Quality Score", f"{quality_score}/100"]
    ]

    score_table = Table(
        score_data,
        colWidths=[3 * inch, 2 * inch]
    )

    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(score_table)

    # FEEDBACK
    story.append(
        Paragraph("Improvement Suggestions", heading_style)
    )

    if feedback:

        for item in feedback:
            story.append(
                Paragraph(f"- {item}", normal_style)
            )

    else:
        story.append(
            Paragraph("No suggestions available.", normal_style)
        )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Generated by Resume Analyzer",
            styles["Italic"]
        )
    )

    pdf.build(story)

    buffer.seek(0)

    return buffer.getvalue()
