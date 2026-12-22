
import pymupdf
from pathlib import Path


# Folder to save sample resumes
DATA_FOLDER = Path("data")

DATA_FOLDER.mkdir(exist_ok=True)


# Dummy resume information
resumes = {
    "resume_01.pdf": """
KALYANA SUNDAR
Python Developer

PROFESSIONAL SUMMARY
Entry-level Python Developer with knowledge of
Python programming, data analysis and automation.

TECHNICAL SKILLS
Python, SQL, Pandas, NumPy, Git and Flask.

PROJECTS
Developed a Resume Analyzer application.
Created a Data Analysis Dashboard using Python.

EDUCATION
Bachelor of Engineering in Electronics
""",

    "resume_02.pdf": """
PRIYA MENON
Data Analyst

PROFESSIONAL SUMMARY
Data Analyst with knowledge of data processing,
reporting and business intelligence.

TECHNICAL SKILLS
Python, SQL, Excel, Power BI and Tableau.

PROJECTS
Sales Performance Analysis.
Customer Data Visualization Dashboard.

EDUCATION
Bachelor of Computer Science
""",

    "resume_03.pdf": """
ARUN KUMAR
Machine Learning Engineer

PROFESSIONAL SUMMARY
Aspiring Machine Learning Engineer interested
in predictive modelling and deep learning.

TECHNICAL SKILLS
Python, Scikit-learn, TensorFlow, PyTorch,
Pandas and NumPy.

PROJECTS
Customer Churn Prediction.
Image Classification using CNN.

EDUCATION
Bachelor of Engineering
""",

    "resume_04.pdf": """
DIVYA RAJ
Business Analyst

PROFESSIONAL SUMMARY
Business Analyst with knowledge of business
reporting, data interpretation and analytics.

TECHNICAL SKILLS
SQL, Excel, Python, Power BI and Statistics.

PROJECTS
Business Performance Dashboard.
Revenue and Sales Analysis.

EDUCATION
Bachelor of Business Administration
"""
}


# Generate PDF files
for filename, resume_text in resumes.items():

    pdf_path = DATA_FOLDER / filename

    document = pymupdf.open()

    page = document.new_page()

    page.insert_textbox(
        pymupdf.Rect(50, 50, 550, 750),
        resume_text.strip(),
        fontsize=11,
        fontname="helv",
        lineheight=1.5
    )

    document.save(pdf_path)

    document.close()

    print(f"Created successfully: {filename}")


print("\nAll sample PDF resumes created.")
