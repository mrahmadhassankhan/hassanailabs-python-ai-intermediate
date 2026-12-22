# Bonus exercise 30: a streaming summary and a request limit

Add `POST /summarise/stream` that returns the summary in pieces with `StreamingResponse` (read the model with
`streamGenerateContent?alt=sse`). Then add a dependency `limit_requests` that allows at most 5 requests per minute for
each client address (`request.client.host`) and answers 429 after that. Test both with `TestClient`.

A solution is in `bonus-solution.py`.
