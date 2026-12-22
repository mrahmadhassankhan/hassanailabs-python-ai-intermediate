# Exercise 36 hints

1. `build_parser`: lesson 29. `format_answer`: `", ".join(data["sources"]) or "none"` gives "none" for an empty list.
2. `ask`: `r = http.post("/ask", json=...)`, `r.raise_for_status()`, `return format_answer(r.json())`.
3. `stream`: `with http.stream("POST", "/ask/stream", json=...) as r:`, then `r.raise_for_status()` and
   `for piece in r.iter_text():`. Keep the pieces in a list and join them at the end.
4. `main`: `http = http or httpx.Client(base_url=args.url, timeout=60)`. The check passes FastAPI's `TestClient`, which has
   the same `post` and `stream` methods, so your code cannot tell the difference.
