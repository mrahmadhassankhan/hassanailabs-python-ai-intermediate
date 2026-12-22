# Review: lessons 25 to 28

Answer each question first, then read the answer.

1. Why is NumPy code without Python loops so much faster?
   **Answer:** the loop runs inside compiled code over a block of numbers of one type, instead of one Python object at a time.
2. What does the temperature do to softmax?
   **Answer:** it divides the scores first: low makes the best choice more certain, high makes the choices more even.
3. Why use `Decimal` for money in a report?
   **Answer:** floats cannot store values like 0.1 exactly, and the small errors add up; Decimal is exact.
4. Why normalise embeddings before a search?
   **Answer:** then the cosine similarity is a plain dot product, and one matrix product scores every document.
5. What should a RAG system do when no chunk is similar enough?
   **Answer:** say it does not know, instead of letting the model guess from unrelated text.
