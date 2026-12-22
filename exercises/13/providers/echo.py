__all__ = ["Provider"]


class Provider:
    name = "echo"

    def reply(self, prompt):
        return f"echo: {prompt}"
