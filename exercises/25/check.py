# Checks exercise 25. Run: python check.py   (checks starter.py)
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("softmax gives probabilities that add up to 1, sharper at a low temperature")
def _():
    m = c.load()
    p = m.softmax(np.array([2.0, 1.0, 0.1]))
    same(np.round(p, 3).tolist(), [0.659, 0.242, 0.099], "softmax([2.0, 1.0, 0.1]) rounded")
    same(round(float(m.softmax(np.array([2.0, 1.0, 0.1]), 0.5)[0]), 3), 0.864, "the first probability at temperature 0.5")
    big = m.softmax(np.array([1000.0, 999.0]))
    same(bool(np.isfinite(big).all()), True, "softmax of [1000, 999] has no nan or inf (subtract the max)")


@c.test("top_k returns the indexes of the best scores, best first")
def _():
    same(c.load().top_k(np.array([0.2, 0.9, 0.1, 0.7, 0.5]), 3), [1, 3, 4], "top_k(scores, 3)")


@c.test("normalise_rows gives every row a length of 1")
def _():
    got = c.load().normalise_rows(np.array([[3.0, 4.0], [0.0, 2.0]]))
    same(np.round(got, 3).tolist(), [[0.6, 0.8], [0.0, 1.0]], "normalise_rows([[3, 4], [0, 2]])")


@c.test("call_costs works on whole arrays")
def _():
    got = c.load().call_costs(np.array([1000, 200_000]), np.array([500, 1000]), 0.30, 2.50)
    same(np.round(got, 6).tolist(), [0.00155, 0.0625], "call_costs(...)")


@c.test("sample picks words by probability, repeatably with a seed")
def _():
    m = c.load()
    words = np.array(["Lahore", "Karachi", "Paris"])
    a = m.sample(words, np.array([5.0, 1.0, -5.0]), 20, seed=1)
    same(a, m.sample(words, np.array([5.0, 1.0, -5.0]), 20, seed=1), "two samples with the same seed")
    same(all(type(w) is str for w in a), True, "every sampled word is a str")
    same(a.count("Lahore") >= 15 and "Paris" not in a, True, "Lahore most of the time and never Paris")


c.done()
