# Bonus exercise 2: a Vector for embeddings

AI search compares texts as lists of numbers called vectors (lesson 27). Write a `Vector` class that holds a list of
floats and supports:

- `len(v)`, `v[i]` and `repr(v)`,
- `v + w` and `v * 2` (each returns a new Vector), and `2 * v` too (`__rmul__`),
- `v @ w`: the dot product, `sum(a * b for a, b in zip(...))` (the `@` operator calls `__matmul__`),
- `abs(v)`: the length, the square root of `v @ v`.

Then write `cosine(v, w) = (v @ w) / (abs(v) * abs(w))` and try it on `Vector([1, 2, 3])` and `Vector([2, 4, 6])`:
the answer is 1.0, because they point the same way. A solution is in `bonus-solution.py`.
