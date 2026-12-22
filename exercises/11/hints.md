# Exercise 11 hints

1. In `AIError.__init__(self, message, status)`, call `super().__init__(message)` so `str(e)` shows the message, then
   store `self.status = status`. `RateLimitError.__init__(self, message, retry_after=1.0)` calls
   `super().__init__(message, 429)` and stores `self.retry_after`.
2. `error_from` is a chain of `if` statements that `return` an object: `return RateLimitError(message)`,
   `return AuthError(message, status)`, and so on. `parse_reply`: `try: return json.loads(text)` and
   `except json.JSONDecodeError as e: raise AIError("reply was not JSON", 200) from e`.
3. `status_of`: `try: return reply["error"]["code"]` and `except (KeyError, TypeError): return 200`. `call_all`: two
   lists; in the loop, `try: results.append(call())` and `except AIError as e: errors.append(e)`; after the loop,
   `raise ExceptionGroup("some calls failed", errors)` if `errors` is not empty.
