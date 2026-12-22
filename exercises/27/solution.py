# Exercise 27: semantic search with embeddings and NumPy
# A solution. Run: python check.py solution.py
import re

import numpy as np


def cosine(a, b):
    """Direction, not length."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def normalise(m):
    """Every row to length 1."""
    m = np.asarray(m, dtype=float)
    return m / np.linalg.norm(m, axis=1, keepdims=True)


def top_k(query, docs, k):
    """The k best rows for the query."""
    q = np.asarray(query, dtype=float)
    q = q / np.linalg.norm(q)
    scores = docs @ q
    best = np.argsort(scores)[::-1][:k]
    return [(int(i), round(float(scores[i]), 3)) for i in best]


def keyword_hits(question, texts):
    """Texts that share a word of 4+ letters with the question."""
    asked = {w for w in re.findall(r"[a-z]+", question.lower()) if len(w) >= 4}
    return [i for i, t in enumerate(texts) if asked & set(re.findall(r"[a-z]+", t.lower()))]


def search(question, texts, embed, k=2):
    """Semantic search: by meaning, not by words."""
    docs = normalise([embed(t) for t in texts])
    return [texts[i] for i, _ in top_k(embed(question), docs, k)]
