# Bonus exercise 27: an embedding cache on disk

Embedding the same FAQ on every start wastes time and quota. Write `load_or_embed(texts, embed, path)`: if `path`
(a `.npy` file) exists and a JSON file next to it lists exactly the same texts, load the vectors with `np.load`;
otherwise embed them, save the vectors with `np.save` and the texts as JSON. Print whether it loaded or embedded, and
run it twice.

A solution is in `bonus-solution.py`.
