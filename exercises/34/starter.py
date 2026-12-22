"""Exercise 34: a small agent with two tools.  Fill in the five TODOs, then run: python check.py"""
import inspect

TOOLS = {}
TYPES = {str: "STRING", int: "INTEGER", float: "NUMBER", bool: "BOOLEAN"}


def tool(fn):
    # TODO 1: add fn to TOOLS under its name (fn.__name__), then return fn unchanged.
    return fn


def declaration(fn):
    # TODO 2: {"name": ..., "description": the first line of the docstring, "parameters": {"type": "OBJECT",
    # "properties": {name: {"type": TYPES[annotation]}}, "required": [names with no default]}}.
    # Use inspect.signature(fn).parameters and inspect.getdoc(fn).
    raise NotImplementedError


@tool
def word_count(text: str) -> int:
    """Count the words in a text."""
    return len(text.split())


@tool
def convert(amount: float, rate: float) -> float:
    """Convert an amount of money with an exchange rate."""
    if rate <= 0:
        raise ValueError("the rate must be positive")
    return round(amount * rate, 2)


def check_call(call):
    # TODO 3: None when call is allowed, otherwise a short reason: the name is not in TOOLS, the argument names are
    # not exactly the function's parameters, or a value has the wrong type (an int is fine for a float).
    raise NotImplementedError


def run_tool(call):
    # TODO 4: {"error": reason} when check_call refuses it; otherwise {"result": the function's return value}, or
    # {"error": the message} when the tool raises ValueError.
    raise NotImplementedError


def run_agent(model, question, max_steps=4):
    # TODO 5: the agent loop. model(contents, declarations) returns one part. A "functionCall": run it, append the
    # call (role "model") and a functionResponse (role "user") to contents, and go on. Text: return it. After
    # max_steps calls, return "stopped: too many steps".
    raise NotImplementedError
