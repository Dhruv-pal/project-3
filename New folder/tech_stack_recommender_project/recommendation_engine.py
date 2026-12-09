"""
Content-based Tech Stack Recommender.
Uses TF-IDF vectors and cosine similarity to rank career roles.
"""
from pathlib import Path
import csv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_FILE = Path(__file__).parent / "data" / "raw_skills.csv"

def load_roles(path=DATA_FILE):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def recommend(user_skills, top_n=3, path=DATA_FILE):
    """Return top-N roles ranked by cosine similarity to user skills."""
    skills = [s.strip() for s in user_skills if s and s.strip()]
    # De-duplicate without changing the user's order.
    skills = list(dict.fromkeys(s.lower() for s in skills))
    if len(skills) < 3:
        raise ValueError("Please enter at least three different skills or interests.")

    roles = load_roles(path)
    if not roles:
        return []

    documents = [r["skills"].replace(";", " ") for r in roles]
    user_profile = " ".join(skills)

    # Fit on item descriptions and the user profile so both share one vocabulary.
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(documents + [user_profile])
    user_vector = matrix[-1]
    scores = cosine_similarity(user_vector, matrix[:-1]).flatten()

    ranked = []
    for role, score in zip(roles, scores):
        ranked.append({
            "job_role": role["job_role"],
            "skills": role["skills"].split(";"),
            "description": role["description"],
            "score": float(score),
            "match_percent": round(float(score) * 100, 1)
        })
    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:max(1, min(int(top_n), len(ranked)))]

def trending_roles(top_n=3, path=DATA_FILE):
    """Cold-start fallback: show first roles as a clearly labelled starter list."""
    return [
        {"job_role": r["job_role"], "skills": r["skills"].split(";"),
         "description": r["description"], "score": None, "match_percent": None}
        for r in load_roles(path)[:top_n]
    ]
