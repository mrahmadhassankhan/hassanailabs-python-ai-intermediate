import numpy as np


def cosine(a, b):
    """1 = same direction, 0 = unrelated, -1 = opposite. The length does not matter, only the direction."""
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


refund = np.array([0.9, 0.1, 0.0])                  # pretend 3-number embeddings
money = np.array([1.8, 0.3, 0.1])                   # same direction as refund, twice as long
weather = np.array([0.0, 0.2, 0.9])
print(round(cosine(refund, money), 3), round(cosine(refund, weather), 3))

unit = money / np.linalg.norm(money)                # normalise: same direction, length 1
print(round(float(np.linalg.norm(unit)), 3))
r1 = refund / np.linalg.norm(refund)
print(round(float(r1 @ unit), 3))                   # for unit vectors, the dot product IS the cosine
