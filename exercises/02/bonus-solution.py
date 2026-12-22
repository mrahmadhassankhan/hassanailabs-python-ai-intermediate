# Bonus exercise 2: a Vector for embeddings (one solution)
import math


class Vector:
    def __init__(self, values):
        self.values = [float(v) for v in values]

    def __len__(self):
        return len(self.values)

    def __getitem__(self, i):
        return self.values[i]

    def __repr__(self):
        return f"Vector({self.values})"

    def __add__(self, other):
        return Vector([a + b for a, b in zip(self.values, other.values, strict=True)])

    def __mul__(self, k):
        return Vector([a * k for a in self.values])

    __rmul__ = __mul__                     # 2 * v gives the same as v * 2

    def __matmul__(self, other):           # v @ w
        return sum(a * b for a, b in zip(self.values, other.values, strict=True))

    def __abs__(self):                     # abs(v)
        return math.sqrt(self @ self)


def cosine(v, w):
    return (v @ w) / (abs(v) * abs(w))


v, w = Vector([1, 2, 3]), Vector([2, 4, 6])
print(v + w, 2 * v, v @ w, round(abs(v), 3))
print(round(cosine(v, w), 6), round(cosine(v, Vector([3, -1, 0])), 6))
