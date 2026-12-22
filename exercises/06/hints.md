# Exercise 6 hints

1. A function with `yield` in it is a generator: calling it runs nothing until someone asks for a value. In
   `read_prompts`, open the file with `with open(path, encoding="utf-8") as f:`, loop `for line in f:`, strip the line,
   and `yield line` only when it is not empty and does not start with `"#"`.
2. `batches`: keep a list, append each item, and when it has `size` items, `yield` it and start a new list. After the
   loop, yield what is left if it is not empty. `merge`: loop over `streams` and `yield from stream`.
3. `Backoff`: store `tries` and a counter `done = 0`. `__iter__` returns `self`. `__next__` raises `StopIteration` when
   `done == tries`; otherwise it adds 1 to `done` and returns `2 ** (done - 1)`.
