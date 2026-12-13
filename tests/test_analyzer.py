
from analyzer import (
    extract_skills,
    calculate_match,
    extract_categorized_skills,
    analyze_job_keywords
)


def test_extract_skills():

    text = "I know Python, Java and SQL."

    skills = extract_skills(text)

    assert "python" in skills
    assert "java" in skills
    assert "sql" in skills


def test_calculate_match():

    resume = "I know Python and SQL."
    job = "Python, Java and SQL required."

    skills, missing, score = calculate_match(
        resume, job
    )

    assert "python" in skills
    assert "java" in missing
    assert score == 66.67


def test_categorized_skills():

    text = "Python, HTML, CSS and MySQL."

    result = extract_categorized_skills(text)

    assert "Programming Languages" in result
    assert "Web Development" in result
    assert "Database" in result


def test_job_keywords():

    resume = "Python developer with SQL knowledge."
    job = "Python developer required with SQL and Docker."

    matched, missing, score = analyze_job_keywords(
        resume, job
    )

    assert "python" in matched
    assert "docker" in missing
    assert score >= 0
