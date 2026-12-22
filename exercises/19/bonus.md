# Bonus exercise 19: test the client with no server at all

Write `test_client.py` for your solution with `httpx.MockTransport`: a function that receives the request and returns an
`httpx.Response`. Check that `generate` sends the key header and the right URL, that a 500 answer raises
`HTTPStatusError`, and that `safe_generate` returns `"error 500"`. Build the client with
`httpx.Client(base_url="http://test/v1beta", transport=httpx.MockTransport(handler))`.

A solution is in `bonus-solution.py` (run it with `pytest -q bonus-solution.py`).
