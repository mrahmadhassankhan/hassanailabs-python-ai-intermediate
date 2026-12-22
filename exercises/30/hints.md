# Exercise 30 hints

1. `SummariseIn`: `text: str = Field(min_length=1, max_length=5000)` and `sentences: int = Field(2, ge=1, le=5)`. The
   first argument of `Field` is the default.
2. `get_key`: `key = os.getenv("GEMINI_API_KEY")`, then `if not key: raise HTTPException(500, "the server has no API key")`.
   FastAPI turns the exception into a JSON answer with that status.
3. `summarise`: `httpx.post(url, json=..., headers={"x-goog-api-key": key}, timeout=60)`. Check `r.status_code == 429`
   first, then `r.is_error`, before you read `r.json()`. Return `SummariseOut(summary=..., tokens=...)`.
