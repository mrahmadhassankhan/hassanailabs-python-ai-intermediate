# Bonus exercise 8: a rate limiter as a context manager

Write a class `MinInterval(seconds)`. Used as `with limiter:` before each model call, it makes sure that at least
`seconds` pass between the START of one block and the start of the next: `__enter__` sleeps for whatever is missing,
then records the time. Count the total time it waited in `self.waited`.

Test it with `seconds=0.1` and five quick blocks: the whole loop takes about 0.4 s. Then write the same idea as a
`@contextmanager` function that keeps the last start time in a closure. A solution is in `bonus-solution.py`.
