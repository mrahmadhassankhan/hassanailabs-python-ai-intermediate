import os

import httpx
import numpy as np

FAQ = ["You can get a refund within 14 days of payment.",
       "Orders are delivered in 3 to 5 working days.",
       "Reset your password from the login page.",
       "Our shop in Lahore is open from 10 to 8.",
       "We accept cash and card payments.",
       "Track your parcel with the link in your email."]

client = httpx.Client(base_url=os.environ["AI_BASE_URL"] + "/v1beta", headers={"x-goog-api-key": "k"}, timeout=30)


def embed_many(texts):
    body = {"requests": [{"model": "models/practice-embedding", "content": {"parts": [{"text": t}]}} for t in texts]}
    r = client.post("/models/practice-embedding:batchEmbedContents", json=body)   # many texts, one call
    r.raise_for_status()
    return np.array([e["values"] for e in r.json()["embeddings"]], dtype=np.float32)


docs = embed_many(FAQ)
docs = docs / np.linalg.norm(docs, axis=1, keepdims=True)         # normalise once
np.save("faq.npy", docs)                                           # embeddings cost money: save them


def top_k(question, k=2):
    q = embed_many([question])[0]
    q = q / np.linalg.norm(q)
    scores = docs @ q                                              # one dot product per FAQ line
    best = np.argsort(scores)[::-1][:k]
    return [(round(float(scores[i]), 2), FAQ[i]) for i in best]


for question in ["I was charged, can I have my money back?", "when will my package arrive"]:
    print(question)
    for score, text in top_k(question):
        print(f"  {score}  {text}")

keyword = [t for t in FAQ if "money" in t.lower() or "charged" in t.lower()]
print("keyword search for money/charged:", keyword)
