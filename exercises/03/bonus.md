# Bonus exercise 3: a logging mixin

Write a mixin `LogMixin` with an `ask(self, prompt)` method that appends the prompt to `self.log` (create the list the
first time, for example with `getattr(self, "log", [])`), then returns `super().ask(prompt)`.

Then write `class LoggedEcho(LogMixin, EchoModel)` with no body. Ask it two questions and print `LoggedEcho.__mro__`
and the log. Explain to yourself why `super().ask` in the mixin reaches `ChatModel.ask`, even though `LogMixin`
inherits from nothing. A solution is in `bonus-solution.py`.
