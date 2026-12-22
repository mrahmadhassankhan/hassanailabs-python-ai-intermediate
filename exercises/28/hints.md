# Exercise 28 hints

1. `chunk_by_size`: `step = size - overlap`, then `[text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]`.
   `chunk_by_paragraph`: `text.split("\n\n")`, `strip()` each, keep those that are not empty and do not start with `#`.
2. `build_index`: two lists filled in a double loop (files, then their paragraphs), then
   `vectors = np.array([embed(c) for c in chunks])` divided by `np.linalg.norm(vectors, axis=1, keepdims=True)`.
3. `retrieve`: normalise the question vector, `scores = index["vectors"] @ q`, `np.argsort(scores)[::-1][:k]`, and keep
   an index only `if scores[i] >= threshold`. `build_prompt`: `return None` when `found` is empty; otherwise join
   `f"[{n}] {chunk} ({source})"` lines made with `enumerate(found, 1)`.
