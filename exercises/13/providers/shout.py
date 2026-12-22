__all__ = ["Provider"]


class Provider:
    name = "shout"

    def reply(self, prompt):
        return prompt.upper() + "!"


def _helper():
    return "private"
