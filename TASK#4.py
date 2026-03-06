# This program scans multiple resumes in PDF or DOCX format, 
checks for required job skills, and shortlists candidates based on how many skills match.


import os
import pdfplumber
from docx import Document
import pandas as pd

# -------- Job Requirements --------
keywords = ["python", "machine learning", "sql", "data analysis", "communication"]

# -------- Extract Text From PDF --------
def extract_pdf_text(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content
    return text

# -------- Extract Text From DOCX --------
def extract_docx_text(file_path):
    doc = Document(file_path)
    text = ""
    for para in doc.paragraphs:
        text += para.text
    return text

# -------- Keyword Matching --------
def check_keywords(resume_text, keywords):
    resume_text = resume_text.lower()
    score = 0
    
    for word in keywords:
        if word.lower() in resume_text:
            score += 1
            
    return score

# -------- Scan Resume Folder --------
folder = "resumes"
results = []

for file in os.listdir(folder):
    
    path = os.path.join(folder, file)
    
    if file.endswith(".pdf"):
        text = extract_pdf_text(path)
        
    elif file.endswith(".docx"):
        text = extract_docx_text(path)
        
    else:
        continue

    score = check_keywords(text, keywords)

    results.append({
        "Resume": file,
        "Matched Skills": score
    })

# -------- Create Result Table --------
df = pd.DataFrame(results)

df = df.sort_values(by="Matched Skills", ascending=False)

print("\nResume Screening Results:\n")
print(df)

# -------- Shortlist Candidates --------
shortlisted = df[df["Matched Skills"] >= 2]

print("\nShortlisted Candidates:\n")
print(shortlisted)

# -------- Save Report --------
df.to_csv("screening_results.csv", index=False)

print("\nReport saved as screening_results.csv")


# <<<<<<<<<<<<<<<<<<<<<< OUTPUT >>>>>>>>>>>>>>>>>>>>>>>>>

Resume Screening Results

+----------------+----------------+
| Resume         | Matched Skills |
+----------------+----------------+
| resume2.docx   | 4              |
| resume1.pdf    | 3              |
| resume3.pdf    | 1              |
+----------------+----------------+

Shortlisted Candidates

+----------------+----------------+
| Resume         | Matched Skills |
+----------------+----------------+
| resume2.docx   | 4              |
| resume1.pdf    | 3              |
+----------------+----------------+

Report saved as screening_results.csv
