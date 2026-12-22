# Exercise 12 hints

1. `logger = logging.getLogger(name)`, `logger.setLevel(logging.DEBUG)`. Only `if not logger.handlers:` make a
   `logging.FileHandler(path, encoding="utf-8")`, give it `setFormatter(logging.Formatter("..."))` and
   `logger.addHandler(handler)`. Return the logger.
2. In `RedactFilter.filter`, `record.getMessage()` gives the finished text, arguments included. Replace the secret in
   it, store it back in `record.msg`, set `record.args = ()` so nothing is filled in twice, and `return True`.
3. `logger.info("model=%s tokens=%d ms=%d", model, tokens, ms)`. In `safe_call`, put `return fn()` in a `try` and call
   `logger.exception("call failed")` in `except Exception:`. The review parts: `Counter(labels).most_common(k)` and
   `[len(b) for b in batched(range(n_items), size)]`.
