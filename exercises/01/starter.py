# Exercise 1: a ChatSession class for an AI chat app
# Replace each "raise NotImplementedError". Run: python check.py
import copy


class ChatSession:
    opened = 0                                   # class attribute: how many sessions were created

    def __init__(self, user, temperature=0.7, history=None):
        """Store user, set self.temperature (so the setter checks it), and give each session its OWN
        history list: a copy of history, or a new empty list when history is None.
        Add 1 to ChatSession.opened."""
        raise NotImplementedError

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        """Store value in self._temperature. If it is not between 0 and 2,
        raise ValueError("temperature must be between 0 and 2")."""
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data):
        """Make a session from {"user": ..., "temperature": ...}. temperature is optional (0.7)."""
        raise NotImplementedError

    @staticmethod
    def clean(text):
        """Return text with spaces at both ends removed and runs of spaces turned into one space."""
        raise NotImplementedError

    def fork(self):
        """Return a NEW session with the same user and temperature and a deep copy of the history,
        so changing one session never changes the other."""
        raise NotImplementedError
