# Exercise 19 hints

1. `httpx.Client(base_url=base_url + "/v1beta", headers={"x-goog-api-key": key}, timeout=timeout)`. Every request made
   with this client then starts from that URL and sends that header.
2. In `generate`, build the body dict, add `"systemInstruction"` only when `system` is given, then
   `r = client.post(f"/models/{model}:generateContent", json=body)`, `r.raise_for_status()`, and read
   `r.json()["candidates"][0]["content"]["parts"][0]["text"]`.
3. `safe_generate` is a `try` around `generate` with three `except` blocks: `httpx.HTTPStatusError as e` (use
   `e.response.status_code`), `httpx.TimeoutException` and `httpx.ConnectError`. `build_prompt` is
   `PROMPT.substitute(audience=audience, question=question)`.
