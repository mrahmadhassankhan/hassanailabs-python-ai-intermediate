# Exercise 34 hints

1. `tool`: `TOOLS[fn.__name__] = fn` before `return fn`.
2. `declaration`: `params = inspect.signature(fn).parameters` is a dict of name to `Parameter`, with `.annotation` and
   `.default`. A parameter has no default when `p.default is inspect.Parameter.empty`.
3. `check_call`: `set(args) != set(params)` catches missing and extra arguments. For the type, compare with
   `params[name].annotation`, and let an int through where a float is wanted.
4. `run_agent`: `for _ in range(max_steps):`, then `part = model(contents, declarations)`. When `"functionCall"` is not
   in `part`, `return part["text"]`. After the loop, return the stop message.
