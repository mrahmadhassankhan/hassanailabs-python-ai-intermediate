# Exercise 23 explained

A long answer can take ten seconds to finish, but its first words are ready in a fraction of a second. Streaming
shows them at once, so the app feels fast: what users notice is the time to the first token, not the total time.

With `?alt=sse`, Gemini sends server-sent events: lines that start with `data: `, each holding one JSON chunk, with
empty lines between them. `client.stream(...)` keeps the response open and `iter_lines()` gives each line as soon as
it arrives, instead of waiting for the whole body like `client.post` does.

Splitting the work into small generators (`parse_sse`, then `chunk_text`, then `stream_text`) keeps each part easy to
test with plain lists, with no server at all. `show` both displays and keeps the pieces, because the app usually needs
the full answer afterwards, to save it in the history.

Another way: the async version with `httpx.AsyncClient`, `async with client.stream(...)` and `aiter_lines()`, which a
web server needs so one slow stream does not block other users.
