# Bonus 25: top-k and top-p (nucleus) sampling with NumPy.
import numpy as np

from solution import softmax

words = np.array(["Lahore", "Karachi", "Islamabad", "Paris", "pizza", "blue"])
logits = np.array([3.0, 2.8, 2.0, 0.5, -1.0, -3.0])


def top_k_sample(words, logits, k, rng):
    best = np.argsort(logits)[::-1][:k]
    return str(rng.choice(words[best], p=softmax(logits[best])))


def top_p_sample(words, logits, p, rng):
    probs = softmax(logits)
    order = np.argsort(probs)[::-1]
    keep = order[: int(np.searchsorted(np.cumsum(probs[order]), p)) + 1]   # smallest group reaching p
    return str(rng.choice(words[keep], p=probs[keep] / probs[keep].sum()))


rng = np.random.default_rng(0)
for name, pick in [("top-k=2", lambda: top_k_sample(words, logits, 2, rng)),
                   ("top-p=0.9", lambda: top_p_sample(words, logits, 0.9, rng))]:
    picked, counts = np.unique([pick() for _ in range(1000)], return_counts=True)
    print(name, dict(zip(picked.tolist(), counts.tolist())))
