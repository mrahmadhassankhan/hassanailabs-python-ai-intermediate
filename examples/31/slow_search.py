"""Similarity search in plain Python. Slow on purpose: profile it with  python -m cProfile -s cumtime slow_search.py"""
import math
import time

from data import make_docs, make_query


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cosine(a, b):
    return dot(a, b) / (norm(a) * norm(b))


def search(query, docs, k=3):
    scores = [cosine(query, d) for d in docs]
    return sorted(range(len(docs)), key=lambda i: scores[i], reverse=True)[:k]


if __name__ == "__main__":
    docs, query = make_docs(), make_query()
    start = time.perf_counter()
    for _ in range(10):                                   # ten questions
        best = search(query, docs)
    print(f"top 3: {best}  10 searches in {time.perf_counter() - start:.2f} s")
