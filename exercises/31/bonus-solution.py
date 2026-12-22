"""Bonus 31 (solution): a slow and a fast retrieve over 2,000 practice chunks, checked to give the same answers."""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "practice"))
from embedder import embed  # noqa: E402

chunks = [f"note {i}: about {['refunds', 'delivery', 'passwords', 'courses', 'invoices'][i % 5]} number {i}"
          for i in range(2000)]
questions = [f"question {i} about {['refunds', 'delivery', 'passwords'][i % 3]}" for i in range(100)]


def slow(questions):
    vectors = [embed(c) for c in chunks]                   # re-embedded for every call: the hot spot
    answers = []
    for q in questions:
        qv = embed(q)
        scores = [sum(a * b for a, b in zip(qv, v)) for v in vectors]
        answers.append(sorted(range(len(chunks)), key=scores.__getitem__, reverse=True)[:3])
    return answers


index = np.array([embed(c) for c in chunks])               # once, when the index is built


def fast(questions, k=3):
    q = np.array([embed(x) for x in questions])
    scores = q @ index.T                                    # all questions against all chunks at once
    top = np.argpartition(scores, -k, axis=1)[:, -k:]
    order = np.take_along_axis(scores, top, axis=1).argsort(axis=1)[:, ::-1]
    return np.take_along_axis(top, order, axis=1).tolist()


start = time.perf_counter()
a = slow(questions)
print(f"slow: {time.perf_counter() - start:.2f} s")
start = time.perf_counter()
b = fast(questions)
print(f"fast: {time.perf_counter() - start:.3f} s")
scores = np.array([embed(x) for x in questions]) @ index.T      # ties are possible, so compare the scores
same = sum(np.allclose(sorted(scores[i][x]), sorted(scores[i][y])) for i, (x, y) in enumerate(zip(a, b)))
print(f"the same top 3 scores for {same} of {len(a)} questions")
