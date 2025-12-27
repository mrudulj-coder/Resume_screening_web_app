from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def score_resumes(job_description: str, resumes: dict, top_k: int = 8):
    """
    resumes: { filename: resume_text }
    returns: list of dicts with score + explanation
    """

    documents = [job_description] + list(resumes.values())

    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=5000
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    jd_vector = tfidf_matrix[0]
    resume_vectors = tfidf_matrix[1:]

    similarities = cosine_similarity(jd_vector, resume_vectors)[0]
    feature_names = np.array(vectorizer.get_feature_names_out())

    results = []

    for idx, (filename, resume_vector) in enumerate(zip(resumes.keys(), resume_vectors)):
        score = similarities[idx]

        # Element-wise product to find shared importance
        contribution = jd_vector.multiply(resume_vector)

        # Get top contributing features
        top_indices = contribution.toarray()[0].argsort()[-top_k:][::-1]
        keywords = feature_names[top_indices]
        keywords = [kw for kw in keywords if kw.strip()]

        results.append({
            "candidate": filename,
            "match_score": round(float(score * 100), 2),
            "top_keywords": keywords
        })

    results.sort(key=lambda x: x["match_score"], reverse=True)
    return results
