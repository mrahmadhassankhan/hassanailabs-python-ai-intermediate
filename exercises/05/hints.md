# Exercise 5 hints

1. A TypedDict lists its keys as annotations: `role: Role` and `text: str` (delete the `pass`). Function hints go after
   each parameter and after the brackets: `def make_message(role: Role, text: str) -> Message:`.
2. `last_user_text(messages: list[Message]) -> str | None`, and change the last line to `return None`. mypy --strict
   also wants every function fully annotated, which is why it lists errors for the functions you have not done yet.
3. A Protocol method has a body of three dots: `def generate(self, prompt: str) -> str: ...`. The generic function is
   `def first[T](items: list[T], default: T) -> T:`. If the check says mypy is missing, run `pip install mypy` inside
   your virtual environment.
