# Exercise 6 explained

A generator function pauses at every `yield` and continues from the same place when the next value is requested. That
makes it lazy: `read_prompts` holds one line in memory, not the whole file, and `batches` never builds the full list,
which is why it works even on `itertools.count()`, an endless stream. The AI world is full of data that is too big or
that arrives slowly: datasets with millions of rows, and model replies streamed piece by piece.

`yield from stream` hands out every value of another iterable, so `merge` reads several files as one stream.

`Backoff` shows what a generator does for you: an iterator class needs `__iter__` (return yourself) and `__next__`
(return the next value, or raise `StopIteration` when finished). A `for` loop calls `iter()` once and then `next()`
until it sees `StopIteration`. Because the object keeps its own counter, it is used up after one loop, just like a
generator.

Another way to write `Backoff` is a generator function: `def backoff(tries): for i in range(tries): yield 2 ** i`.
The class version is useful when the object needs more methods, such as `reset()`.
