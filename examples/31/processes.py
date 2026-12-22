"""Processes help when the program computes: four chunks of slow, pure-Python work."""
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

from slow_search import cosine
from data import make_docs, make_query


def score_chunk(seed):
    docs, query = make_docs(3000, seed=seed), make_query()
    return max(cosine(query, d) for d in docs)


if __name__ == "__main__":                                 # needed: each process imports this file
    seeds = [1, 2, 3, 4]
    score_chunk(0)                                         # warm up once, so the first timing is fair
    start = time.perf_counter()
    results = [score_chunk(s) for s in seeds]
    print(f"one by one: {time.perf_counter() - start:.2f} s")

    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(score_chunk, seeds))
    print(f"4 threads:   {time.perf_counter() - start:.2f} s   (the GIL: one thread runs Python at a time)")

    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(score_chunk, seeds))
    print(f"4 processes: {time.perf_counter() - start:.2f} s")
