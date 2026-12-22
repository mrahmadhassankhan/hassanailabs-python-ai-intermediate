# Checks exercise 31. Run: python check.py   (checks starter.py)
import os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("time_it returns the fastest of the runs")
def _():
    waits = iter([0.05, 0.01, 0.03])
    best = c.load().time_it(lambda: time.sleep(next(waits)), repeat=3)
    if not 0.009 <= best < 0.03:
        raise AssertionError(f"runs of 0.05, 0.01 and 0.03 s should give about 0.01, but time_it gave {best:.3f}")


@c.test("hottest finds the slow function in a profile")
def _():
    def quick():
        return sum(range(10))

    def slow_part():
        total = 0
        for i in range(300_000):
            total += i * i
        return total

    def job():
        quick()
        slow_part()
    same(c.load().hottest(job), "slow_part", "hottest(job)")


@c.test("unique_words counts different words, fast")
def _():
    m = c.load()
    same(m.unique_words(["The cat", "the dog and THE cat"]), 4, "unique_words of two short texts")
    texts = [" ".join(f"w{i}" for i in range(j, j + 1000)) for j in range(0, 100_000, 1000)]
    start = time.perf_counter()
    same(m.unique_words(texts), 100_000, "unique_words of 100,000 different words")
    took = time.perf_counter() - start
    if took > 0.5:
        raise AssertionError(f"100,000 words took {took:.2f} s: use a set")


@c.test("top_k gives the most similar rows, with no Python loop")
def _():
    m = c.load()
    same(m.top_k([1, 0], [[0, 1], [2, 0.1], [1, 1], [-1, 0]], k=2), [1, 2], "top_k([1, 0], 4 rows, k=2)")
    rng = random.Random(3)
    matrix = [[rng.uniform(-1, 1) for _ in range(64)] for _ in range(20_000)]
    import numpy as np
    big = np.array(matrix)
    start = time.perf_counter()
    for _ in range(5):
        m.top_k(big[0], big, k=3)
    took = (time.perf_counter() - start) / 5
    same(m.top_k(big[0], big, k=3)[0], 0, "the best match for row 0 is row 0")
    if took > 0.1:
        raise AssertionError(f"one search over 20,000 rows took {took:.3f} s: use a matrix product")


@c.test("ask_all asks in threads and keeps the order")
def _():
    def ask(q):
        time.sleep(0.1)
        return q.upper()
    start = time.perf_counter()
    got = c.load().ask_all([f"q{i}" for i in range(8)], ask)
    took = time.perf_counter() - start
    same(got, [f"Q{i}" for i in range(8)], "the answers, in order")
    if took > 0.4:
        raise AssertionError(f"8 calls of 0.1 s took {took:.2f} s: they should run at the same time")


c.done()
