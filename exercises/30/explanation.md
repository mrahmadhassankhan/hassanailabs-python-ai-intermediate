# Exercise 30 explained

- **Pydantic does the checking.** Because `summarise` takes a `SummariseIn`, FastAPI reads the JSON body into it. An
  empty text or 9 sentences never reaches your code: the client gets a 422 with the reason.
- **`Depends(get_key)`.** FastAPI calls `get_key` before every request to `/summarise` and passes the result in. The
  key lives only on the server; the browser or app that calls `/summarise` never sees it. A test can swap the
  dependency with `app.dependency_overrides`.
- **Your own status codes.** The client should not see the model's raw errors. 503 says "busy, try again later", 502
  says "the server behind me failed". `response_model` makes sure only `summary` and `tokens` go back.
- **`TestClient`.** `check.py` calls the app in memory, with no uvicorn and no open port.
