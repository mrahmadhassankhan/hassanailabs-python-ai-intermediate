import numpy as np

from .config import settings


def load_index(db):
    rows = db.execute("SELECT source, text, vector FROM chunks ORDER BY id").fetchall()
    vectors = np.array([np.frombuffer(v, dtype=np.float32) for _, _, v in rows]) if rows else np.zeros((0, 1))
    return [(s, t) for s, t, _ in rows], vectors


def retrieve(db, model, question, k=settings.top_k, threshold=settings.threshold):
    items, vectors = load_index(db)
    if not items:
        return []
    scores = vectors @ model.embed([question])[0]
    best = [i for i in np.argsort(scores)[::-1][:k] if scores[i] >= threshold]
    return [{"source": items[i][0], "text": items[i][1], "score": round(float(scores[i]), 2)} for i in best]


def build_prompt(found, question):
    context = "\n".join(f"[{n}] {f['text']}" for n, f in enumerate(found, 1))
    return f"Context:\n{context}\n\nQuestion: {question}"
