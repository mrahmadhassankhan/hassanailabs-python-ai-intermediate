# Exercise 23 hints

1. `parse_sse` is a loop with `if line.startswith("data: "): yield json.loads(line.removeprefix("data: "))`.
   `chunk_text`: `candidates = chunk.get("candidates") or []`, return `""` when it is empty, otherwise
   `"".join(part.get("text", "") for part in candidates[0]["content"]["parts"])`.
2. `stream_text`: `with client.stream("POST", "/models/practice:streamGenerateContent?alt=sse", json=body) as r:`,
   then `r.raise_for_status()`, then `for chunk in parse_sse(r.iter_lines()):` and `yield` the non-empty texts.
3. `show`: call `write(piece)` inside the loop and also keep the pieces in a list. `time_to_first`: take
   `start = time.perf_counter()` before the loop and record `time.perf_counter() - start` only for the first piece.
