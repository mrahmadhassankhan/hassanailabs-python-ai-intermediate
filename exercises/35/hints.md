# Exercise 35 hints

1. `to_blob`: `np.asarray(vector, dtype=np.float32).tobytes()`. `from_blob`: `np.frombuffer(blob, dtype=np.float32)`.
2. `store_chunks`: count the rows before and after an `executemany("INSERT OR IGNORE ...")`; the difference is what was
   added.
3. `search`: build a matrix with `np.array([from_blob(v) for ...])`, then `matrix @ q / (norms of the rows * norm of q)`,
   then lesson 28's `argsort`, `[::-1][:k]` and the threshold.
4. `last_turns`: `ORDER BY id DESC LIMIT ?` gives the newest first; `list(reversed(...))` puts them back in order.
5. `answer_question`: check `if not found` first, so the model is not called. `sorted({source for source, _, _ in found})`
   gives the sources.
