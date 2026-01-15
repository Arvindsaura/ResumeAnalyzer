
from sklearn.metrics.pairwise import cosine_similarity

def semantic_similarity(embedder, t1, t2):
    v = embedder.encode([t1, t2], convert_to_numpy=True, normalize_embeddings=True)
    return float(cosine_similarity([v[0]], [v[1]])[0][0])

def proficiency_score(skill_ratio, similarity):
    return round((0.6 * skill_ratio + 0.4 * similarity) * 100, 2)
