# Bonus exercise 3: a logging mixin (one solution)
from solution import EchoModel


class LogMixin:
    def ask(self, prompt):
        self.log = getattr(self, "log", []) + [prompt]
        return super().ask(prompt)               # the next class in the MRO: EchoModel, then ChatModel


class LoggedEcho(LogMixin, EchoModel):
    pass


bot = LoggedEcho()
print(bot.ask("hello"), "|", bot.ask("what is a mixin?"))
print([c.__name__ for c in LoggedEcho.__mro__])
print(bot.log)
