"""Exercise 31 (solution): measure, profile, and make it faster."""
import cProfile
import pstats
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np


def time_it(fn, repeat=5):
    best = float("inf")
    for _ in range(repeat):
        start = time.perf_counter()
        fn()
        best = min(best, time.perf_counter() - start)
    return best


def hottest(fn):
    profiler = cProfile.Profile()
    profiler.runcall(fn)
    stats = pstats.Stats(profiler).get_stats_profile().func_profiles
    return max((name for name, p in stats.items() if p.file_name != "~"), key=lambda n: stats[n].tottime)


def unique_words(texts):
    seen = set()
    for text in texts:
        seen.update(text.lower().split())
    return len(seen)


def top_k(query, matrix, k=3):
    matrix = np.asarray(matrix, dtype=float)
    q = np.asarray(query, dtype=float)
    scores = matrix @ q / (np.linalg.norm(matrix, axis=1) * np.linalg.norm(q))
    return np.argsort(scores)[::-1][:k].tolist()


def ask_all(questions, ask, workers=8):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(ask, questions))
