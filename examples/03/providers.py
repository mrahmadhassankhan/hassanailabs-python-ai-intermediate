from abc import ABC, abstractmethod


class Model(ABC):                                   # an abstract base class
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def generate(self, prompt):                     # every real model MUST write this
        ...

    def ask(self, prompt):                          # shared code, written once
        return f"[{self.name}] " + self.generate(prompt.strip())


class EchoModel(Model):
    def generate(self, prompt):
        return prompt


class ShoutModel(EchoModel):
    def __init__(self, name, marks=3):
        super().__init__(name)                      # let the parent set name first
        self.marks = marks

    def generate(self, prompt):
        return super().generate(prompt).upper() + "!" * self.marks


for m in [EchoModel("echo"), ShoutModel("shout")]:
    print(m.ask("  hello there "))
print(isinstance(ShoutModel("s"), Model), issubclass(ShoutModel, EchoModel), issubclass(EchoModel, ShoutModel))
try:
    Model("abstract")
except TypeError as e:
    print(e)
