import numpy as np

docs = np.load("faq.npy")                                          # the vectors saved by search.py
sim = docs @ docs.T                                                # every line against every line
print(docs.shape, "->", sim.shape)
print(np.round(sim[:4, :4], 2))
np.fill_diagonal(sim, -1)                                          # ignore each line against itself
i, j = np.unravel_index(np.argmax(sim), sim.shape)
print("most similar pair:", i, j, round(float(sim[i, j]), 2))
