"""A PRACTICE embedder: turns text into a list of numbers with no key and no internet.

It is NOT a real embedding model. Each of the first dimensions is a hand-made "concept" (money, delivery,
account, greetings, ...): words from the same concept land on the same dimension, so "refund" and "charged"
point the same way. Other words are spread over a few extra dimensions by a hash. A real model, such as
Gemini's embedding models, learns thousands of dimensions from data and understands far more.
"""
import hashlib
import math
import re

CONCEPTS = {
    "money": "refund refunds money pay paid payment charge charged bill billing invoice price cost costs card "
             "cash expensive cheap fee fees",
    "delivery": "order orders parcel package delivery deliver delivered shipping ship shipped track tracking "
                "late arrive arrived courier",
    "account": "account password login log sign username email reset locked profile",
    "greeting": "hello hi hey thanks thank bye goodbye morning",
    "python": "python code function functions class classes loop loops list lists dict variable variables "
              "module modules script error errors bug bugs",
    "ai": "ai model models prompt prompts token tokens gemini llm chatbot embedding embeddings vector vectors "
          "rag retrieval",
    "food": "food pizza burger lunch dinner breakfast eat eating restaurant menu biryani tea coffee",
    "weather": "weather rain sunny hot cold temperature wind storm",
    "time": "time hour hours today tomorrow week weekend open opening close closing monday sunday",
    "security": "secret secrets key keys safe safety attack hacker injection leak leaked",
    "place": "city karachi lahore london paris address shop store branch",
    "health": "doctor medicine sick pain fever hospital",
}
WORD_TO_DIM = {w: i for i, (_, words) in enumerate(CONCEPTS.items()) for w in words.split()}
EXTRA = 8
DIMS = len(CONCEPTS) + EXTRA


def words(text):
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w not in WORD_TO_DIM and w.endswith("s") and w[:-1] in WORD_TO_DIM:
            w = w[:-1]
        out.append(w)
    return out


def embed(text):
    """Return a list of DIMS floats with length 1 (a unit vector)."""
    vec = [0.0] * DIMS
    for w in words(text):
        if w in WORD_TO_DIM:
            vec[WORD_TO_DIM[w]] += 1.0
        elif len(w) > 2:
            h = int(hashlib.md5(w.encode()).hexdigest(), 16)
            vec[len(CONCEPTS) + h % EXTRA] += 0.3
    size = math.sqrt(sum(x * x for x in vec)) or 1.0
    return [round(x / size, 6) for x in vec]
