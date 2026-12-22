# Exercise 2: a Prompt that works with len, +, in, [], ==, sets and if (solution)
# Run: python check.py solution.py


class Prompt:
    def __init__(self, text):
        self.text = " ".join(text.split())       # clean spaces once, here

    def __repr__(self):
        return f"Prompt({self.text!r})"

    def __len__(self):
        return len(self.text.split())

    def __add__(self, other):
        if isinstance(other, Prompt):
            other = other.text
        if not isinstance(other, str):
            return NotImplemented
        return Prompt(self.text + " " + other)

    def __contains__(self, word):
        return word.lower() in self.text.lower().split()

    def __getitem__(self, index):
        words = self.text.split()
        if isinstance(index, slice):
            return Prompt(" ".join(words[index]))
        return words[index]

    def __eq__(self, other):
        return isinstance(other, Prompt) and self.text == other.text

    def __hash__(self):
        return hash(self.text)

    def __bool__(self):
        return bool(self.text)
