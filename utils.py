import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ✅ Extract text from PDF
def extract_text_from_pdf(pdf_file):
    text = ""
    pdf_reader = PyPDF2.PdfReader(pdf_file)

    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()

    return text


# ✅ Similarity calculation
def calculate_similarity(resume_text, job_description):
    text_data = [resume_text, job_description]

    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(text_data)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return similarity[0][0]


# ✅ Smart keyword detection (NO GENERIC WORDS)
def get_missing_keywords(resume_text, job_description):
    skill_keywords = [
        "python", "java", "c++", "machine learning", "deep learning", "nlp",
        "data science", "tensorflow", "pytorch", "scikit-learn",
        "pandas", "numpy", "sql", "power bi", "tableau",
        "data analysis", "algorithms", "statistics", "excel",
        "computer vision", "artificial intelligence", "ml"
    ]

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    missing = []

    for skill in skill_keywords:
        if skill in job_description and skill not in resume_text:
            missing.append(skill)

    return missing