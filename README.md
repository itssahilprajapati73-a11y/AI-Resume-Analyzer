# AI Resume Analyzer

An interactive Python-based Resume Analyzer built using Streamlit. It analyzes PDF resumes, extracts important information, identifies skills, and compares them with a given job description.

## Live Demo

https://ai-resume-analyzer-d6tpp8bsesv2fkaybftfau.streamlit.app/

## GitHub Repository

https://github.com/itssahilprajapati73-a11y/AI-Resume-Analyzer

## Features

- PDF Resume Upload
- Email and Phone Number Extraction
- Education Detection
- Experience Detection
- Skills Extraction
- Job Description Matching

- Resume Quality Score
- Missing Skills Identification
- PDF Analysis Report Download
- Professional Dark Dashboard

## Technologies Used

- Python
- Streamlit
- PyPDF2
- Pandas
- Scikit-learn
- ReportLab
- Regular Expressions

## Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── analyzer.py
├── resume_parser.py
├── utils.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/itssahilprajapati73-a11y/AI-Resume-Analyzer.git
```

2. Open the project folder:

```bash
cd AI-Resume-Analyzer
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python -m streamlit run app.py
```

## How It Works

1. Upload a resume in PDF format.
2. Enter a job description.
3. Click the Analyze button.
4. View extracted resume information and matching results.
5. Download the PDF analysis report.

## Project Purpose

The purpose of this project is to simplify resume analysis and help users understand their skills, resume information, and job description matching results.

## Developer

**Hariom Sahil Prajapati**
## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Resume Analysis
![Analysis Results](screenshots/analysis.png)

### PDF Report
![PDF Report](screenshots/report.png)

