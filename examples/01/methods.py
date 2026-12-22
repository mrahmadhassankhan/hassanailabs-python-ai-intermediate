class Message:
    roles = ("user", "model")

    def __init__(self, role, text):
        self.role = role
        self.text = text

    @classmethod
    def from_dict(cls, data):               # cls is the class itself
        return cls(data["role"], data["parts"][0]["text"])

    @staticmethod
    def clean(text):                        # no self, no cls: a plain function
        return " ".join(text.split())

    def __repr__(self):
        return f"Message({self.role!r}, {self.text!r})"


raw = {"role": "model", "parts": [{"text": "Hello there"}]}
print(Message.from_dict(raw))
print(Message.clean("  too    many   spaces "))
print(Message("user", "hi").clean(" also works "))
