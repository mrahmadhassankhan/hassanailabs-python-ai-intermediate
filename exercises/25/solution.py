# Exercise 25: NumPy for model scores and costs
# A solution. Run: python check.py solution.py
import numpy as np


def softmax(logits, temperature=1.0):
    """Stable softmax with a temperature."""
    z = np.asarray(logits, dtype=float) / temperature
    e = np.exp(z - z.max())
    return e / e.sum()


def top_k(scores, k):
    """Indexes of the k best, best first."""
    return [int(i) for i in np.argsort(scores)[::-1][:k]]


def normalise_rows(m):
    """Every row scaled to length 1."""
    m = np.asarray(m, dtype=float)
    return m / np.linalg.norm(m, axis=1, keepdims=True)


def call_costs(tokens_in, tokens_out, price_in, price_out):
    """The cost of every call, with no loop."""
    return (np.asarray(tokens_in) * price_in + np.asarray(tokens_out) * price_out) / 1_000_000


def sample(words, logits, n, seed=0, temperature=1.0):
    """n words, picked by probability."""
    rng = np.random.default_rng(seed)
    return [str(w) for w in rng.choice(words, size=n, p=softmax(logits, temperature))]
