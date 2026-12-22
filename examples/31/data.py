"""Fake embeddings for the speed lessons: 5000 documents, 128 numbers each, always the same."""
import random


def make_docs(n=5000, dim=128, seed=7):
    rng = random.Random(seed)
    return [[rng.uniform(-1, 1) for _ in range(dim)] for _ in range(n)]


def make_query(dim=128, seed=99):
    rng = random.Random(seed)
    return [rng.uniform(-1, 1) for _ in range(dim)]
