# Checks exercise 27. Run: python check.py   (checks starter.py)
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "practice"))
from _check import Check, same
from embedder import embed          # the practice embedder: no key, no internet

c = Check(__file__)
FAQ = ["You can get a refund within 14 days of payment.", "Orders are delivered in 3 to 5 working days.",
       "Reset your password from the login page.", "Our shop in Lahore is open from 10 to 8."]


@c.test("cosine compares directions, not lengths")
def _():
    m = c.load()
    same(round(m.cosine(np.array([1.0, 0.0]), np.array([5.0, 0.0])), 3), 1.0, "cosine of [1, 0] and [5, 0]")
    same(round(m.cosine(np.array([1.0, 0.0]), np.array([0.0, 2.0])), 3), 0.0, "cosine of [1, 0] and [0, 2]")
    same(round(m.cosine(np.array([1.0, 1.0]), np.array([1.0, 0.0])), 3), 0.707, "cosine of [1, 1] and [1, 0]")


@c.test("normalise gives every row a length of 1")
def _():
    got = c.load().normalise(np.array([[3.0, 4.0], [1.0, 0.0]]))
    same(np.round(np.linalg.norm(got, axis=1), 6).tolist(), [1.0, 1.0], "the lengths of the rows")


@c.test("top_k scores every row with one matrix product")
def _():
    m = c.load()
    docs = m.normalise(np.array([[1.0, 0.0], [0.6, 0.8], [0.0, 1.0]]))
    same(m.top_k(np.array([0.0, 3.0]), docs, 2), [(2, 1.0), (1, 0.8)], "top_k([0, 3], docs, 2)")


@c.test("keyword_hits misses a question with other words")
def _():
    m = c.load()
    same(m.keyword_hits("When will my parcel be delivered?", FAQ), [1], "keyword_hits for 'delivered'")
    same(m.keyword_hits("I want my money back", FAQ), [], "keyword_hits for 'money back' (no shared word)")


@c.test("search finds answers by meaning with the practice embedder")
def _():
    m = c.load()
    same(m.search("I want my money back", FAQ, embed, k=1), [FAQ[0]], "search for 'I want my money back'")
    same(m.search("I cannot sign in", FAQ, embed, k=1), [FAQ[2]], "search for 'I cannot sign in'")


c.done()
