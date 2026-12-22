# Exercise 20 hints

1. `build_request`: start with `config = {"temperature": temperature}` and add keys with `if`; then
   `body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": config}` and add
   `"systemInstruction"` only when `system` is given.
2. `read_reply`: `if not data.get("candidates"): raise ValueError("no answer")`; the tokens are
   `data["usageMetadata"]["totalTokenCount"]`. `parse_label`: `re.search(r"\{.*\}", text, re.DOTALL)`, then
   `json.loads(m.group(0))`, then check `result["label"] in allowed`.
3. `generate_with_retry`: a `for attempt in range(tries)` loop; `break` when `r.status_code != 429`, else
   `time.sleep(wait * 2 ** attempt)`. After the loop, `r.raise_for_status()` and `return r.json()`. SQLite:
   `with conn:` around `CREATE TABLE IF NOT EXISTS` and the `INSERT`; then
   `dict(conn.execute("SELECT model, SUM(tokens) FROM calls GROUP BY model").fetchall())`.
