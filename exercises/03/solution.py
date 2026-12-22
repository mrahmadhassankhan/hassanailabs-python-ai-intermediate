# Exercise 3: model providers behind one abstract class, plus a fallback built by composition (solution)
# Run: python check.py solution.py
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
    name = "echo"

    def complete(self, prompt):
        return "echo: " + prompt


class OfflineModel(ChatModel):
    name = "offline"

    def complete(self, prompt):
        raise ConnectionError("offline")


class FallbackModel(ChatModel):
    def __init__(self, models):
        self.models = models                       # has-a list of models

    def complete(self, prompt):
        for model in self.models:
            try:
                return model.complete(prompt)
            except ConnectionError:
                continue                           # try the next one
        raise RuntimeError("all models failed")


def make(name):
    return ChatModel.registry[name]()
