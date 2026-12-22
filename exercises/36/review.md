# Review: lessons 33 to 36, and the whole course

Answer each question first, then read the answer.

1. Why validate a model's JSON with a Pydantic model when JSON mode is already on?
   **Answer:** JSON mode only promises JSON; a model can still give a label outside your list or a number out of range. Validation catches it, and the program never guesses.
2. Why does the triage table use the ticket id as a primary key with `INSERT OR REPLACE`?
   **Answer:** running the pipeline again updates tickets instead of adding them twice, so it is safe to rerun and only new tickets cost calls.
3. In an agent, who runs the tools: the model or your code?
   **Answer:** your code. The model only asks with a function call; your code checks it against the allow-list, runs it, and sends back the result.
4. Why does an agent loop need `max_steps`?
   **Answer:** a model can keep asking for tools without ever answering; the limit makes sure the loop ends and the cost stays bounded.
5. How are embeddings stored in the capstone's SQLite database?
   **Answer:** as float32 bytes in a BLOB column (`tobytes`), read back with `np.frombuffer`.
6. When does the notes assistant not call the model at all?
   **Answer:** when no chunk scores above the threshold; it answers "I don't know" at once, with no cost.
7. How do the capstone's tests run with no network and no key?
   **Answer:** `app.dependency_overrides` swaps the real model client and database for a FakeModel and a temporary database, and TestClient calls the app in memory.
8. Name four things from the security checklist.
   **Answer:** the key only in the server's environment; limits on every input; placeholders in SQL; the model called only with fenced notes and no tools; errors turned into short messages; logs without question text.
9. What did this course add to the beginner course, in one sentence per part?
   **Answer:** clean code (typing, classes, errors, modules, tests); data (files, SQLite, regex, NumPy, pandas); models (httpx, the Gemini API, async, streaming, embeddings, RAG); and products (a command line, FastAPI, speed, security, two projects, an agent and the capstone).
