"""
Cosine similarity-based relevance checker between base paper and reference PDFs.
Uses sentence-transformers for semantic embeddings.
"""
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

_model = None


def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def _chunk_text(text: str, max_words: int = 500) -> list[str]:
    """Splits text into chunks for embedding."""
    words = text.split()
    chunks = []
    for i in range(0, len(words), max_words):
        chunks.append(" ".join(words[i:i + max_words]))
    return chunks


def _embed_text(text: str) -> np.ndarray:
    """Embeds text by averaging chunk embeddings."""
    model = _get_model()
    chunks = _chunk_text(text)
    if not chunks:
        return np.zeros(384)
    embeddings = model.encode(chunks)
    return np.mean(embeddings, axis=0)


def calculate_relevance(base_text: str, ref_text: str) -> float:
    """
    Calculates cosine similarity between base paper and a reference paper.

    Args:
        base_text (str): Full text of base paper.
        ref_text (str): Full text of reference paper.

    Returns:
        float: Similarity percentage (0-100).
    """
    base_emb = _embed_text(base_text).reshape(1, -1)
    ref_emb = _embed_text(ref_text).reshape(1, -1)
    sim = cosine_similarity(base_emb, ref_emb)[0][0]
    return round(float(sim) * 100, 2)


def get_relevance_badge(score: float) -> str:
    """Returns color badge based on relevance score."""
    if score >= 70:
        return "🟢 High"
    elif score >= 40:
        return "🟡 Medium"
    else:
        return "🔴 Low"
