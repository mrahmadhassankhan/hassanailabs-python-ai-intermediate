# Exercise 28: a tiny RAG (review of lessons 25 to 28)
# A solution. Run: python check.py solution.py
import numpy as np


def chunk_by_size(text, size, overlap):
    """Fixed-size chunks that overlap."""
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]


def chunk_by_paragraph(text):
    """One chunk per paragraph, no headings."""
    return [p.strip() for p in text.split("\n\n") if p.strip() and not p.strip().startswith("#")]


def build_index(docs, embed):
    """Chunks, where they came from, and their normalised vectors."""
    chunks, sources = [], []
    for name, text in docs.items():
        for chunk in chunk_by_paragraph(text):
            chunks.append(chunk)
            sources.append(name)
    vectors = np.array([embed(c) for c in chunks], dtype=float)
    vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
    return {"chunks": chunks, "sources": sources, "vectors": vectors}


def retrieve(index, question, embed, k=2, threshold=0.5):
    """The best chunks that are similar enough."""
    q = np.asarray(embed(question), dtype=float)
    scores = index["vectors"] @ (q / np.linalg.norm(q))
    best = np.argsort(scores)[::-1][:k]
    return [(index["chunks"][i], index["sources"][i]) for i in best if scores[i] >= threshold]


def build_prompt(question, found):
    """Numbered context with sources, then the question."""
    if not found:
        return None
    context = "\n".join(f"[{n}] {chunk} ({source})" for n, (chunk, source) in enumerate(found, 1))
    return f"Answer only from the context and cite the numbers.\n\nContext:\n{context}\n\nQuestion: {question}"
