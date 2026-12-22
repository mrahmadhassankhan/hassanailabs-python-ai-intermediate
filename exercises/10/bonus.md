# Bonus exercise 10: a token-aware chat window

A model limits tokens, not messages. Write `TokenWindow(max_tokens)` with `add(text)`, keeping messages in a `deque`.
After each add, drop messages from the LEFT while the total tokens (estimate: `len(text) // 4 + 1` per message) is over
`max_tokens`. Keep the running total in an attribute `total`, so you never recount, and add
`__len__`.

Try `max_tokens=20` with five messages of different lengths and print the window after each add.
A solution is in `bonus-solution.py`.
