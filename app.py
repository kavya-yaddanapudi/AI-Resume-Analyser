from flask import Flask, render_template, request
from PyPDF2 import PdfReader
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

skills_list = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Flask",
    "Machine Learning",
    "Data Science"
]

@app.route("/", methods=["GET", "POST"])
def index():

    extracted_skills = []
    score = 0
    missing_skills = []

    if request.method == "POST":

        file = request.files["resume"]

        if file:

            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)

            # Read PDF
            reader = PdfReader(filepath)

            text = ""

            for page in reader.pages:
                text += page.extract_text()

            # Skill Detection
            for skill in skills_list:
                if skill.lower() in text.lower():
                    extracted_skills.append(skill)

            # Score Calculation
            score = len(extracted_skills) * 10

            if score > 100:
                score = 100

            # Missing Skills
            for skill in skills_list:
                if skill not in extracted_skills:
                    missing_skills.append(skill)

    return render_template(
        "index.html",
        skills=extracted_skills,
        score=score,
        missing_skills=missing_skills
    )

if __name__ == "__main__":
    app.run(debug=True)