# Exercise 2: a Prompt that works with len, +, in, [], ==, sets and if
# Replace each "raise NotImplementedError". Run: python check.py


class Prompt:
    def __init__(self, text):
        self.text = " ".join(text.split())       # clean spaces once, here

    def __repr__(self):
        """repr(Prompt("Hi there")) gives: Prompt('Hi there')"""
        raise NotImplementedError

    def __len__(self):
        """len(prompt) is the number of WORDS (not characters)."""
        raise NotImplementedError

    def __add__(self, other):
        """Prompt + Prompt and Prompt + "text" both give a NEW Prompt, joined with one space.
        For any other type, return NotImplemented."""
        raise NotImplementedError

    def __contains__(self, word):
        """"refund" in prompt is True when the word appears, ignoring upper and lower case."""
        raise NotImplementedError

    def __getitem__(self, index):
        """prompt[0] gives the first word (a str). prompt[1:3] gives a NEW Prompt of those words."""
        raise NotImplementedError

    def __eq__(self, other):
        """Two Prompts are equal when their text is equal."""
        raise NotImplementedError

    def __hash__(self):
        """Equal prompts need equal hashes, so they can be dict keys (a cache of replies)."""
        raise NotImplementedError

    def __bool__(self):
        """An empty prompt is False."""
        raise NotImplementedError
