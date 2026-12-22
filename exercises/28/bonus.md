# Bonus exercise 28: measure your retrieval

Write five test questions for the notes in `examples/28/notes/`, each with a piece of text that the right chunk
contains. Compute the hit rate of your `retrieve` with k=1, then with k=2 (a hit when the right chunk is in the list).
Then try hybrid scores: 0.6 times the vector score plus 0.4 times the share of the question's words found in the chunk,
and compare the hit rates.

A solution is in `bonus-solution.py`.
