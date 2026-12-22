# Exercise 27 hints

1. `cosine`: `float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))`. `normalise`:
   `m / np.linalg.norm(m, axis=1, keepdims=True)` (lesson 25).
2. `top_k`: normalise the query (`q / np.linalg.norm(q)`), then `scores = docs @ q` gives one score per row. `np.argsort`
   reversed and cut to k gives the indexes; build `(int(i), round(float(scores[i]), 3))` pairs.
3. `keyword_hits`: a set of the question's words with `len(w) >= 4`, then keep `i` where that set and the text's words
   share something (`&`). `search`: `docs = normalise([embed(t) for t in texts])`, then `top_k(embed(question), docs, k)`
   and return the texts at those indexes.
