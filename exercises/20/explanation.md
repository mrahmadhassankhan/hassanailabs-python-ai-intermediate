# Exercise 20 explained

`build_request` is the whole Gemini request in one place: the conversation (`contents`), the rules for the model
(`systemInstruction`), and the settings (`generationConfig`). With a `responseSchema`, the model must answer with JSON
of that shape, which is far more reliable than asking for JSON in the prompt. `parse_label` still checks the result,
because your code, not the model, is responsible for what happens next.

`read_reply` handles the answer you did not expect: a blocked prompt has `promptFeedback` and no `candidates`, so
`data["candidates"][0]` would fail with a confusing KeyError. Raising a clear ValueError is kinder to the caller.

A 429 means you sent too much, too fast for your quota. Waiting longer after each try (exponential backoff) lets the
limit reset instead of hammering it. A real app also reads the retry delay the API sends, and gives up after a while.

Logging tokens per call in SQLite answers "what does this app cost?" with one GROUP BY. That is lessons 17 to 20 in
one small program: SQL, regex, httpx and the real API.
