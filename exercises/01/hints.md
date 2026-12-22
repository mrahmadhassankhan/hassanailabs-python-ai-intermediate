# Exercise 1 hints

1. In `__init__`, write `self.temperature = temperature`: assigning to the property runs your setter, so the check
   happens in one place. For the history, `list(history)` makes a new list from the one passed in, and `[]` makes a
   new empty one: `self.history = list(history) if history is not None else []`.
2. The counter lives on the class: `ChatSession.opened += 1`. Writing `self.opened += 1` would create a new attribute
   on the object and leave the class attribute at 0. In the setter, store the value in `self._temperature` (with an
   underscore), never in `self.temperature`, or the setter calls itself forever.
3. `from_dict` uses `cls(...)` and `data.get("temperature", 0.7)`. `clean` is `" ".join(text.split())`. `fork` makes
   `ChatSession(self.user, self.temperature)` and sets its history to `copy.deepcopy(self.history)`.
