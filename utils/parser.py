import re
import PyPDF2
import docx

skills_list = [
    "python",
    "sql",
    "machine learning",
    "excel",
    "power bi",
    "tableau",
    "java",
    "react",
    "data analytics"
]

def extract_resume_text(file):

    text = ""

    if file.name.endswith(".pdf"):

        pdf_reader = PyPDF2.PdfReader(file)

        for page in pdf_reader.pages:
            text += page.extract_text()

    elif file.name.endswith(".docx"):

        doc = docx.Document(file)

        for para in doc.paragraphs:
            text += para.text

    return text.lower()

def extract_resume_details(text):

    name = text.split("\n")[0]

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    education = []

    if "btech" in text or "mtech" in text:
        education.append("Engineering")

    experience = len(re.findall(r"internship|experience", text))

    projects = len(re.findall(r"project", text))

    return {
        "name": name,
        "skills": found_skills,
        "education": education,
        "experience_count": experience,
        "projects_count": projects
    }