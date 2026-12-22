from dataclasses import dataclass


@dataclass
class Message:
    role: str
    text: str


class ToolCall:                                     # a plain class
    __match_args__ = ("name", "args")               # the order for positional patterns

    def __init__(self, name, args):
        self.name, self.args = name, args


def handle(item):
    match item:
        case Message("user", text) if "?" in text:  # a class pattern plus a guard
            return f"question: {text}"
        case Message(role="model"):                 # match on a keyword
            return "a model reply"
        case ToolCall("weather", {"city": city}):   # thanks to __match_args__
            return f"get the weather for {city}"
        case _:
            return "something else"


for x in [Message("user", "Why?"), Message("model", "Because."), ToolCall("weather", {"city": "Lahore"}), 42]:
    print(handle(x))
