__all__ = ["build_prompt"]                  # what "from aiapp.prompts import *" brings in

SYSTEM = "You are a helpful assistant. Answer in one sentence."


def build_prompt(question):
    return f"{SYSTEM}\n\nQuestion: {question}"


def _clean(text):                           # a leading _ means "private to this module"
    return " ".join(text.split())
