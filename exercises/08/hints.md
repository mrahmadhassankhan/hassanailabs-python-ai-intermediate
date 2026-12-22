# Exercise 8 hints

1. `__enter__` runs at the start of `with` and returns the object that `as` receives: usually `self`. `__exit__` runs at
   the end, error or not; it gets the error's type (or `None`) and returns `True` to swallow the error or `False` to let
   it continue. In `Timer`, store `time.perf_counter()` in `__enter__` and the difference in `__exit__`.
2. In `temporary`, remember whether the key was there (`missing = key not in settings`) and its old value, set the new
   value, then `try: yield settings` and `finally:` either `del settings[key]` or put the old value back. Delete the
   `raise NotImplementedError` line, but keep a `yield`.
3. `Budget.__exit__`: `if exc_type is BudgetExceeded: self.stopped = True; return True`, otherwise `return False`.
   `first_long`: `for word in words: if len(word) > n: break`, then `else: return None` under the `for`, and finally
   `return word`.
