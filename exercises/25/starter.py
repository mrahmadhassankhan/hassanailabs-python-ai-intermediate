# Exercise 25: NumPy for model scores and costs
# Replace each "raise NotImplementedError". Use NumPy operations, not Python loops. Run: python check.py
import numpy as np


def softmax(logits, temperature=1.0):
    """Divide the logits by temperature, subtract the maximum (so huge numbers do not overflow), take np.exp, and
    divide by the sum. Return an array of probabilities that adds up to 1."""
    raise NotImplementedError


def top_k(scores, k):
    """The indexes of the k highest scores, highest first, as a list of ints (use np.argsort)."""
    raise NotImplementedError


def normalise_rows(m):
    """Divide every row of the 2-D array m by its length (np.linalg.norm with axis=1 and keepdims=True),
    so every row has length 1."""
    raise NotImplementedError


def call_costs(tokens_in, tokens_out, price_in, price_out):
    """tokens_in and tokens_out are arrays with one number per call; prices are dollars per million tokens.
    Return an array with the cost of every call: (tokens_in * price_in + tokens_out * price_out) / 1_000_000."""
    raise NotImplementedError


def sample(words, logits, n, seed=0, temperature=1.0):
    """Pick n words at random, with the probabilities from softmax(logits, temperature), using
    np.random.default_rng(seed).choice. Return a list of str."""
    raise NotImplementedError
