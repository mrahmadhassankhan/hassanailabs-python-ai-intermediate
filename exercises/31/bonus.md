# Bonus exercise 31: profile your RAG

Take `retrieve` from exercise 28 (or the lesson's `rag.py`) and an index of 2,000 chunks of the practice embedder.
Profile 100 questions with `cProfile`, find the hottest function, and make it faster: embed the questions in one batch,
keep the index as a normalised NumPy matrix, and use `np.argpartition` for the top k. Print the time before and after,
and check that the results are the same.

A solution is in `bonus-solution.py`.
