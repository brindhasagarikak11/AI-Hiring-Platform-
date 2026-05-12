from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def calculate_match_score(resume_text, jd_text):

    embeddings = model.encode([resume_text, jd_text])

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    score = round(similarity * 100, 2)

    jd_skills = [
        "python",
        "sql",
        "machine learning",
        "power bi"
    ]

    missing_skills = []

    for skill in jd_skills:
        if skill not in resume_text:
            missing_skills.append(skill)

    return score, missing_skills