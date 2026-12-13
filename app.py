
from flask import Flask, render_template, request

from utils.pdf_extractor import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.resume_matcher import calculate_match

from database.db import (
    initialize_database,
    save_analysis,
    get_analysis_history
)

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/history")
def history():

    analyses = get_analysis_history()

    return render_template(
        "history.html",
        analyses=analyses
    )


@app.route("/analyze", methods=["POST"])
def analyze():

    resume_file = request.files.get("resume")
    job_description = request.form.get("job_description", "")

    if not resume_file or resume_file.filename == "":
        return "Please upload your resume."

    if not resume_file.filename.lower().endswith(".pdf"):
        return "Please upload a PDF file."

    if not job_description.strip():
        return "Please enter a job description."

    try:

        resume_text = extract_text_from_pdf(resume_file)

        if not resume_text.strip():
            return "Unable to read text from this PDF. Please upload a text-based PDF."

        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)

        results = calculate_match(
            resume_text,
            job_description,
            resume_skills,
            job_skills
        )

        save_analysis(results)

        return render_template(
            "result.html",
            results=results,
            resume_skills=resume_skills
        )

    except Exception:

        app.logger.exception("Resume analysis failed")

        return "Analysis failed. Please check the VS Code terminal.", 500


@app.errorhandler(413)
def file_too_large(error):

    return "File too large. Please upload a PDF smaller than 5 MB.", 413


if __name__ == "__main__":
    app.run(debug=True)
