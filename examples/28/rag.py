import os
from pathlib import Path

import httpx
import numpy as np

client = httpx.Client(base_url=os.environ["AI_BASE_URL"] + "/v1beta", headers={"x-goog-api-key": "k"}, timeout=30)
THRESHOLD = 0.5                                       # below this, the notes do not cover the question


def embed_many(texts):
    body = {"requests": [{"content": {"parts": [{"text": t}]}} for t in texts]}
    r = client.post("/models/practice-embedding:batchEmbedContents", json=body)
    r.raise_for_status()
    v = np.array([e["values"] for e in r.json()["embeddings"]], dtype=np.float32)
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def build_index(folder):
    """The index: every chunk, its vector, and where it came from."""
    chunks, sources = [], []
    for path in sorted(Path(folder).glob("*.md")):
        for p in path.read_text(encoding="utf-8").split("\n\n"):
            if p.strip() and not p.startswith("#"):
                chunks.append(p.strip())
                sources.append(path.name)
    return {"chunks": chunks, "sources": sources, "vectors": embed_many(chunks)}


def retrieve(index, question, k=2):
    scores = index["vectors"] @ embed_many([question])[0]
    best = [i for i in np.argsort(scores)[::-1][:k] if scores[i] >= THRESHOLD]
    return [(float(scores[i]), index["chunks"][i], index["sources"][i]) for i in best]


def answer(index, question):
    found = retrieve(index, question)
    if not found:
        return "I don't know: my notes do not cover that.", []
    context = "\n".join(f"[{n}] {text}" for n, (_, text, _) in enumerate(found, 1))
    prompt = ("Answer ONLY from the context. If it is not there, say you don't know. Cite the numbers.\n\n"
              f"Context:\n{context}\n\nQuestion: {question}")
    r = client.post("/models/practice:generateContent", json={"contents": [{"parts": [{"text": prompt}]}]})
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"], sorted({src for _, _, src in found})


if __name__ == "__main__":
    index = build_index("notes")
    print(len(index["chunks"]), "chunks from", len(set(index["sources"])), "files")
    for q in ["How long does a refund take to reach my bank?", "Is delivery free?", "What is the capital of France?"]:
        text, sources = answer(index, q)
        print(f"Q: {q}\nA: {text}\n   sources: {sources}")
