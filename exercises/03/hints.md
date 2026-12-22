# Exercise 3 hints

1. Replace each `raise NotImplementedError` in a class body with a class attribute and a method:
   `name = "echo"` and `def complete(self, prompt): return "echo: " + prompt`. Defining `name` is enough to be
   registered: `__init_subclass__` runs when Python creates the subclass.
2. `OfflineModel.complete` is one line: `raise ConnectionError("offline")`. `make(name)` looks the class up and calls
   it: `return ChatModel.registry[name]()` (the brackets at the end create the object).
3. `FallbackModel` stores `self.models = models` in `__init__`. In `complete`, loop over the models, `return` inside a
   `try`, and `continue` in `except ConnectionError`. After the loop, `raise RuntimeError("all models failed")`.
