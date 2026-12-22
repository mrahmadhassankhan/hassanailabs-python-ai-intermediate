# Exercise 3: model providers behind one abstract class, plus a fallback built by composition
# Replace each "raise NotImplementedError". Run: python check.py
from abc import ABC, abstractmethod


class ChatModel(ABC):
    registry = {}                                  # name -> class, filled in by __init_subclass__

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if getattr(cls, "name", None):
            ChatModel.registry[cls.name] = cls

    @abstractmethod
    def complete(self, prompt):
        ...

    def ask(self, prompt):
        return self.complete(" ".join(prompt.split()))


class EchoModel(ChatModel):
    """name is "echo". complete(prompt) returns "echo: " + prompt."""
    raise NotImplementedError


class OfflineModel(ChatModel):
    """name is "offline". complete(prompt) always raises ConnectionError("offline")."""
    raise NotImplementedError


class FallbackModel(ChatModel):
    """Composition: holds a list of other models and asks them in order.
    __init__(self, models) stores the list. complete(prompt) returns the first answer that does not
    raise ConnectionError. If every model raises it, raise RuntimeError("all models failed")."""
    raise NotImplementedError


def make(name):
    """Return a NEW object of the class registered under name, for example make("echo")."""
    raise NotImplementedError
