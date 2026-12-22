from .prompts import build_prompt           # relative import: prompts.py in the same package
from . import config                        # the module config.py of this package


def ask(question, settings=None):
    settings = settings or config.Settings()
    prompt = build_prompt(question)
    return f"[{settings.model}] would get {len(prompt)} characters"
