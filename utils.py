
import re
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)


# =====================================
# HELPER: SAFE PDF TEXT
# =====================================

def safe_text(text):
    return escape(str(text))


def add_bullet(story, text, style):
    story.append(
        Paragraph(f"&#8226; {safe_text(text)}", style)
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

    email_pattern = (
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    )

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

        if re.search(re.escape(keyword), text, re.IGNORECASE):
            found_experience.append(keyword.title())

    return found_experience if found_experience else [
        "No Experience Details Found"
    ]


# =====================================
# 5. GENERATE PROFESSIONAL PDF REPORT
# =====================================

def generate_report(
    contact,
    education,
    experience,
    skills,
    missing,
    match_score,
    quality_score,
    feedback,
    categorized_skills=None,
    keyword_score=0,
    matched_keywords=None,
    missing_keywords=None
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
        fontSize=21,
        textColor=colors.HexColor("#123C69"),
        alignment=1,
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#64748B"),
        alignment=1,
        spaceAfter=18
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=13,
        textColor=colors.HexColor("#123C69"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        "ReportNormal",
        parent=styles["Normal"],
        fontSize=9,
        leading=14,
        spaceAfter=4
    )

    small_style = ParagraphStyle(
        "ReportSmall",
        parent=styles["Normal"],
        fontSize=8,
        leading=12,
        textColor=colors.HexColor("#475569")
    )

    story = []

    # TITLE
    story.append(
        Paragraph("AI RESUME ANALYZER", title_style)
    )

    story.append(
        Paragraph(
            "Professional Resume Analysis Report",
            subtitle_style
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#2563EB")
        )
    )

    # CANDIDATE DETAILS
    story.append(
        Paragraph("1. Candidate Contact Details", heading_style)
    )

    contact_data = [
        ["Email", safe_text(contact[0])],
        ["Phone", safe_text(contact[1])]
    ]

    contact_table = Table(
        contact_data,
        colWidths=[1.5 * inch, 4.5 * inch]
    )

    contact_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#DBEAFE")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#1E293B")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    story.append(contact_table)

    # EDUCATION
    story.append(
        Paragraph("2. Education Details", heading_style)
    )

    for item in education:
        add_bullet(story, item, normal_style)

    # EXPERIENCE
    story.append(
        Paragraph("3. Experience Details", heading_style)
    )

    for item in experience:
        add_bullet(story, item, normal_style)

    # CATEGORIZED SKILLS
    story.append(
        Paragraph("4. Categorized Technical Skills", heading_style)
    )

    if categorized_skills:

        for category, category_skills in categorized_skills.items():

            story.append(
                Paragraph(
                    f"<b>{safe_text(category)}</b>",
                    normal_style
                )
            )

            story.append(
                Paragraph(
                    safe_text(", ".join(category_skills)),
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph("No categorized skills available.", normal_style)
        )

    # ALL SKILLS
    story.append(
        Paragraph("5. All Skills Found", heading_style)
    )

    if skills:
        add_bullet(story, ", ".join(skills), normal_style)
    else:
        story.append(
            Paragraph("No skills found.", normal_style)
        )

    # MISSING SKILLS
    story.append(
        Paragraph("6. Missing Job Skills", heading_style)
    )

    if missing:
        add_bullet(story, ", ".join(missing), normal_style)
    else:
        story.append(
            Paragraph("No missing skills found.", normal_style)
        )

    # KEYWORD ANALYSIS
    story.append(
        Paragraph("7. Job Description Keyword Analysis", heading_style)
    )

    story.append(
        Paragraph(
            f"<b>Keyword Coverage:</b> {safe_text(keyword_score)}%",
            normal_style
        )
    )

    story.append(
        Paragraph("<b>Matched Keywords</b>", normal_style)
    )

    if matched_keywords:
        add_bullet(
            story,
            ", ".join(matched_keywords),
            normal_style
        )
    else:
        story.append(
            Paragraph("No matched keywords found.", normal_style)
        )

    story.append(
        Paragraph("<b>Missing Keywords</b>", normal_style)
    )

    if missing_keywords:
        add_bullet(
            story,
            ", ".join(missing_keywords),
            normal_style
        )
    else:
        story.append(
            Paragraph("No missing keywords found.", normal_style)
        )

    # ANALYSIS SCORES
    story.append(
        Paragraph("8. Analysis Scores", heading_style)
    )

    score_data = [
        ["Analysis Metric", "Score"],
        ["Job Skill Match", f"{match_score}%"],
        ["Resume Quality", f"{quality_score}/100"],
        ["Keyword Coverage", f"{keyword_score}%"]
    ]

    score_table = Table(
        score_data,
        colWidths=[3.5 * inch, 2.5 * inch]
    )

    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#123C69")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#EFF6FF")),
        ("TEXTCOLOR", (0, 1), (-1, -1), colors.HexColor("#1E293B")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")
    ]))

    story.append(score_table)

    # FEEDBACK
    story.append(
        Paragraph("9. Improvement Suggestions", heading_style)
    )

    if feedback:

        for item in feedback:
            add_bullet(story, item, normal_style)

    else:

        story.append(
            Paragraph(
                "No additional suggestions available.",
                normal_style
            )
        )

    # DISCLAIMER
    story.append(Spacer(1, 20))

    story.append(
        HRFlowable(
            width="100%",
            thickness=0.5,
            color=colors.lightgrey
        )
    )

    story.append(Spacer(1, 8))

    story.append(
        Paragraph(
            "Note: Scores are based on rule-based checks and "
            "keyword matching. They are not official ATS scores "
            "or a guarantee of job selection.",
            small_style
        )
    )

    story.append(Spacer(1, 10))

    story.append(
        Paragraph(
            "Generated by AI Resume Analyzer",
            styles["Italic"]
        )
    )

    pdf.build(story)

    buffer.seek(0)

    return buffer.getvalue()
