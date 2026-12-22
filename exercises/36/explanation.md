# Exercise 36 explained

- **The client knows nothing about models or keys.** It only speaks to your API, which is exactly what any other client
  (a web page, a phone app) would do.
- **`http` as a parameter.** `main` makes a real `httpx.Client` when it runs in the terminal, and the check gives it
  FastAPI's `TestClient` with a fake model behind it, or a client whose server always answers 502. The same code runs in both, with no server and no network in the
  test. That is dependency injection, the same idea as `Depends` on the server.
- **Streaming on the client** is `http.stream(...)` and `iter_text()`: each piece is written as soon as it arrives.
- **Exit statuses** from lesson 29: 0 for an answer, 1 when the server reports a failure, 2 for a wrong command line.
