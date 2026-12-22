"""The same search with NumPy: normalise once, then one matrix product per question."""
import time

import numpy as np

from data import make_docs, make_query

docs = np.array(make_docs())
docs /= np.linalg.norm(docs, axis=1, keepdims=True)       # once, when the index is built


def search(query, k=3):
    q = np.asarray(query) / np.linalg.norm(query)
    scores = docs @ q                                      # 5000 dot products in compiled code
    top = np.argpartition(scores, -k)[-k:]                 # the k best, without sorting all 5000
    return top[np.argsort(scores[top])[::-1]].tolist()


if __name__ == "__main__":
    query = make_query()
    start = time.perf_counter()
    for _ in range(10):
        best = search(query)
    print(f"top 3: {best}  10 searches in {time.perf_counter() - start:.4f} s")
