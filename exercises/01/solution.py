# Exercise 1: a ChatSession class for an AI chat app (solution)
# Run: python check.py solution.py
import copy


class ChatSession:
    opened = 0                                   # class attribute: how many sessions were created

    def __init__(self, user, temperature=0.7, history=None):
        self.user = user
        self.temperature = temperature           # runs the setter, so 5 is refused here too
        self.history = list(history) if history is not None else []
        ChatSession.opened += 1                  # change the class attribute, not self.opened

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if not 0 <= value <= 2:
            raise ValueError("temperature must be between 0 and 2")
        self._temperature = value                # underscore: no endless loop

    @classmethod
    def from_dict(cls, data):
        return cls(data["user"], data.get("temperature", 0.7))

    @staticmethod
    def clean(text):
        return " ".join(text.split())

    def fork(self):
        twin = ChatSession(self.user, self.temperature)
        twin.history = copy.deepcopy(self.history)
        return twin
