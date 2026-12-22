# Exercise 1 explained

`history=None` plus `list(history) if history is not None else []` avoids the mutable default trap: a default list
is created once, when Python reads the `def` line, and would be shared by every call. `None` is safe because it never
changes, and the new list is made inside the function, on every call. Copying a list that was passed in also stops
your object from changing the caller's list.

`opened` is a class attribute, so `ChatSession.opened += 1` changes the one value every session sees.

The property gives `temperature` a single gate: `__init__` and later code both go through the setter, so no session
can ever hold 5. The real value is stored in `_temperature`. If the setter assigned `self.temperature`, it would call
itself again and again until Python stops it with a `RecursionError`.

`from_dict` is a classmethod: it receives the class as `cls`, so a subclass of `ChatSession` would build a subclass
object. `clean` is a staticmethod: it needs neither the object nor the class, but it belongs with them.

`fork` uses `copy.deepcopy` because the history is a list of lists. `copy.copy` would make a new outer list that still
holds the same inner lists, so changing a message in the fork would change the original.

Another way to write `fork`: `return ChatSession(self.user, self.temperature, copy.deepcopy(self.history))`. It works
because `__init__` copies the list again with `list(...)`, which is one copy more than needed but still correct.
