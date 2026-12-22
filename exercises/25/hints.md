# Exercise 25 hints

1. `softmax`: `z = np.asarray(logits, dtype=float) / temperature`, then `e = np.exp(z - z.max())`, then `e / e.sum()`.
   Subtracting the maximum does not change the result, but keeps `np.exp` from overflowing.
2. `top_k`: `np.argsort(scores)` gives the indexes from the smallest; reverse with `[::-1]`, take `[:k]`, and turn
   each into `int`. `normalise_rows`: `m / np.linalg.norm(m, axis=1, keepdims=True)`; `keepdims` keeps a column shape
   so broadcasting divides each row by its own length.
3. `call_costs` is one line of arithmetic on arrays. `sample`: `rng = np.random.default_rng(seed)` and
   `rng.choice(words, size=n, p=softmax(logits, temperature))`, then `str(w)` for each.
