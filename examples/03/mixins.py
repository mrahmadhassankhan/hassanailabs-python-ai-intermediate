import json


class JsonMixin:                              # adds one ability; never used alone
    def to_json(self):
        return json.dumps(vars(self))


class TimestampMixin:
    def stamp(self):
        self.created = "2026-12-20"
        return self


class Message(JsonMixin, TimestampMixin):
    def __init__(self, role, text):
        self.role, self.text = role, text


print(Message("user", "hi").stamp().to_json())
