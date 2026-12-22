import json


class ReplyError(Exception):
    pass


def parse(reply):
    try:
        return json.loads(reply)
    except json.JSONDecodeError as e:
        raise ReplyError("the model did not answer in JSON") from e   # keep the cause


try:
    parse("Sure! Here is your JSON: {")
except ReplyError as e:
    print(e, "| cause:", type(e.__cause__).__name__)
    e.add_note("prompt: 'List three colours as JSON'")   # extra context for whoever reads it
    print(e.__notes__)

try:
    try:
        {}["model"]
    except KeyError:
        raise ValueError("no model configured") from None    # hide the inner error on purpose
except ValueError as e:
    print(e, "| cause:", e.__cause__, "| suppressed:", e.__suppress_context__)


def load_settings():
    try:
        return open("settings-missing.json")
    except FileNotFoundError:
        print("  logging the problem, then passing it on")
        raise                                                # a bare raise re-raises the same error


try:
    load_settings()
except FileNotFoundError as e:
    print("caller got:", type(e).__name__)
