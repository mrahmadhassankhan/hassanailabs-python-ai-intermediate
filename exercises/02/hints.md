# Exercise 2 hints

1. `__repr__` returns an f-string with `!r`: `f"Prompt({self.text!r})"`. `__len__` counts words:
   `len(self.text.split())`. `__bool__` is `bool(self.text)`.
2. In `__add__`, turn a Prompt into its text first: `if isinstance(other, Prompt): other = other.text`. If `other`
   is still not a `str`, `return NotImplemented`. Otherwise return `Prompt(self.text + " " + other)`.
3. `__getitem__` gets either a number or a `slice` object. Split the text into words; for a slice, return
   `Prompt(" ".join(words[index]))`, otherwise `words[index]`. `__eq__` checks `isinstance(other, Prompt)` and
   compares the texts, and `__hash__` returns `hash(self.text)`, so equal prompts have equal hashes.
