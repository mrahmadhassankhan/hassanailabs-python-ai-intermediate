# Exercise 7 explained

A closure is an inner function that remembers the variables of the function it was made in. `counter` keeps `count`
alive after `make_counter` has returned, and every new counter gets its own `count`. `nonlocal` is needed because
`count += 1` assigns: without it, Python would treat `count` as a new local variable and raise `UnboundLocalError`.

A decorator is a function that takes a function and returns a new one: `@log_calls` above `def ask` means
`ask = log_calls(ask)`. The wrapper accepts `*args, **kwargs` so it works for any function, and `@wraps(fn)` copies the
name and docstring, so `help()`, logs and tracebacks still show `ask` instead of `wrapper`.

`retry(times)` is a decorator factory: `retry(times=3)` runs first and returns the real decorator. Catching only
`ConnectionError` matters: retrying a bug such as `ValueError` would only repeat the same failure, and slower.

`tool` returns the function unchanged; its only job is the side effect of registering it, which is how AI frameworks
collect the tools a model may call (lesson 34).

The late binding fix works because a default value is computed once, when the lambda is created, while a free variable
`i` is looked up when the lambda is called, after the loop has finished. Another fix: `functools.partial(operator.mul, i)`.
