# Review: lessons 17 to 20

Answer each question first, then read the answer.

1. Why must SQL values go in with `?` placeholders?
   **Answer:** the values are sent apart from the SQL, so text a user (or a model) wrote can never change the query.
2. What does `with conn:` do in sqlite3?
   **Answer:** it is a transaction: commit when the block ends, roll back if it raises.
3. What is the difference between `.*` and `.*?`?
   **Answer:** `.*` is greedy and takes as much as it can; `.*?` is lazy and stops at the first possible end.
4. Why reuse one `httpx.Client` instead of calling `httpx.post` each time?
   **Answer:** it keeps the connection open, and holds the base URL, headers and timeout in one place.
5. What does a 429 from the Gemini API mean, and what should the code do?
   **Answer:** too many requests for your quota right now; wait (longer each time) and try again.
