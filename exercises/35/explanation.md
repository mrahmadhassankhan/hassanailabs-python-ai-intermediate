# Exercise 35 explained

- **Vectors in SQLite.** SQLite has no vector type, but a BLOB holds raw bytes. 4 bytes per float32 number, stored with
  `tobytes` and read back with `frombuffer`, is compact and exact.
- **`INSERT OR IGNORE` with a UNIQUE text** makes ingesting idempotent: run it again with the same notes and nothing is
  added, so you never pay to embed the same chunk twice.
- **Search** is lesson 27 and 28 again, now reading from the database: cosine scores, the top k, and a threshold.
- **History in SQLite** survives a restart of the server. Only the last few turns go back to the model, so the prompt
  stays small.
- **`answer_question`** takes `embed` and `generate` as parameters. The real app passes functions that call the API;
  the check passes small fakes, so it is fast, free and the same every time. The model is never called when the notes
  do not cover the question.
