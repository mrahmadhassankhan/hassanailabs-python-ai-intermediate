# Exercise 27: semantic search with embeddings and NumPy
# Replace each "raise NotImplementedError". Run: python check.py
# The check passes in a practice embedder: embed(text) gives a list of floats, with no key and no internet.
import re

import numpy as np


def cosine(a, b):
    """Cosine similarity of two vectors: a @ b divided by the product of their lengths, as a float."""
    raise NotImplementedError


def normalise(m):
    """Divide every row of the 2-D array m by its length, so every row has length 1. Return a float array."""
    raise NotImplementedError


def top_k(query, docs, k):
    """query is one vector, docs a 2-D array of NORMALISED rows. Normalise the query, score every row with one
    matrix product (docs @ q), and return [(index, score), ...] for the k best, best first (index int,
    score float rounded to 3 places)."""
    raise NotImplementedError


def keyword_hits(question, texts):
    """The indexes of the texts that share at least one word of 4 or more letters with the question
    (lowercase, words = re.findall(r"[a-z]+", ...)). This is the old way, for comparison."""
    raise NotImplementedError


def search(question, texts, embed, k=2):
    """Embed every text and the question with embed(), and return the k most similar texts, best first."""
    raise NotImplementedError
