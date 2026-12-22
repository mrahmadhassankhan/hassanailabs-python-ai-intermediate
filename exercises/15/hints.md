# Exercise 15 hints

1. The fixture needs one line: `monkeypatch.setenv("GEMINI_API_KEY", "test-key")`. Tests that list `key` as a
   parameter get it automatically, and monkeypatch undoes it after each test.
2. `http = MagicMock()`, then `http.post.return_value = fake_response(200, REPLY)`. Now `http.post(...)` returns that
   fake response, and `client.ask("Hi", http)` should give `"Hello!"`.
3. After the call, `http.post.assert_called_once_with(URL, headers={...}, json={...})` must match the call EXACTLY,
   keyword names included. For the retry test, `http.post.side_effect = [fake_response(500), fake_response(200, REPLY)]`
   returns one item per call; `http.post.call_count` counts the calls.
