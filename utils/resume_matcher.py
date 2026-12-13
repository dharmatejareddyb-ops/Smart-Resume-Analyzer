
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Recommendations for commonly missing skills
SKILL_RECOMMENDATIONS = {
    "Python": "Practice Python programming, functions, OOPs and problem-solving.",
    "Java": "Strengthen Java fundamentals, OOPs and data structures.",
    "JavaScript": "Learn JavaScript fundamentals, DOM manipulation and events.",
    "HTML": "Learn HTML structure, semantic tags and forms.",
    "CSS": "Practice CSS layouts, Flexbox, Grid and responsive design.",
    "React": "Build small frontend applications using React components and hooks.",
    "Node.js": "Learn Node.js fundamentals and backend API development.",
    "Flask": "Build Python web applications using Flask routes and templates.",
    "Django": "Explore Django models, views, templates and ORM.",
    "SQL": "Practice SQL queries, joins, grouping and subqueries.",
    "MySQL": "Practice database design and MySQL queries.",
    "Machine Learning": "Study supervised learning, unsupervised learning and model evaluation.",
    "Deep Learning": "Learn neural networks and frameworks such as TensorFlow or PyTorch.",
    "Artificial Intelligence": "Strengthen AI fundamentals and explore practical AI applications.",
    "NLP": "Learn text preprocessing, tokenization and NLP techniques.",
    "Data Science": "Practice data cleaning, analysis and visualization.",
    "Data Analysis": "Work with real datasets and practice extracting useful insights.",
    "Pandas": "Practice data manipulation and analysis using Pandas.",
    "NumPy": "Learn NumPy arrays and numerical operations.",
    "Scikit-learn": "Build and evaluate machine learning models using Scikit-learn.",
    "TensorFlow": "Explore neural network development using TensorFlow.",
    "PyTorch": "Practice building and training models using PyTorch.",
    "Git": "Practice Git commands, branching and version control.",
    "GitHub": "Upload projects and learn collaboration using GitHub.",
    "REST API": "Learn REST principles and practice building API endpoints.",
    "AWS": "Explore AWS cloud fundamentals and basic cloud deployment.",
    "Azure": "Learn Microsoft Azure cloud services and deployment.",
    "Docker": "Learn containerization and create Docker images for applications."
}


def calculate_match(resume_text, job_description, resume_skills, job_skills):

    # Normalize skills for comparison
    resume_skill_set = {skill.lower() for skill in resume_skills}

    # Find matched skills
    matched_skills = [
        skill for skill in job_skills
        if skill.lower() in resume_skill_set
    ]

    # Find missing skills
    missing_skills = [
        skill for skill in job_skills
        if skill.lower() not in resume_skill_set
    ]

    # Calculate skill matching percentage
    if job_skills:
        skill_score = (len(matched_skills) / len(job_skills)) * 100
    else:
        skill_score = 0

    # Calculate text similarity using TF-IDF
    similarity_score = 0

    if resume_text.strip() and job_description.strip():

        try:
            vectorizer = TfidfVectorizer(stop_words="english")

            vectors = vectorizer.fit_transform([
                resume_text,
                job_description
            ])

            similarity_score = cosine_similarity(
                vectors[0:1],
                vectors[1:2]
            )[0][0] * 100

        except ValueError:
            similarity_score = 0

    # Calculate final match score
    final_score = (0.7 * skill_score) + (0.3 * similarity_score)

    # Generate personalized recommendations
    recommendations = []

    for skill in missing_skills:

        recommendation = SKILL_RECOMMENDATIONS.get(
            skill,
            f"Learn and practice {skill} through a small practical project."
        )

        recommendations.append(recommendation)

    # Additional feedback
    if not job_skills:
        recommendations.append(
            "The job description contains no recognized technical skills. "
            "Try providing a more detailed job description."
        )

    if not missing_skills and job_skills:
        recommendations.append(
            "Great! All detected job-description skills are present "
            "in your resume. Continue improving your project descriptions."
        )

    return {
        "match_score": round(final_score, 2),
        "skill_score": round(skill_score, 2),
        "similarity_score": round(similarity_score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommendations": recommendations
    }
