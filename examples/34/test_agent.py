"""Test the agent loop with a scripted model: no network, the same result every time."""
from agent import run_agent


class ScriptedModel:
    def __init__(self, *parts):
        self.parts = list(parts)
        self.seen = []                                     # what the agent sent each time

    def __call__(self, contents, declarations):
        self.seen.append(contents[-1]["parts"][0])
        return self.parts.pop(0)


def call(name, **args):
    return {"functionCall": {"name": name, "args": args}}


def test_tool_then_answer():
    model = ScriptedModel(call("add", a=2, b=3), {"text": "It is 5."})
    assert run_agent(model, "2 + 3?") == "It is 5."
    assert model.seen[1] == {"functionResponse": {"name": "add", "response": {"result": 5}}}


def test_a_tool_that_is_not_allowed():
    model = ScriptedModel(call("delete_files", path="/"), {"text": "I cannot do that."})
    run_agent(model, "Clean up the disk")
    assert model.seen[1]["functionResponse"]["response"] == {"error": "delete_files is not an allowed tool"}


def test_wrong_arguments_are_refused():
    model = ScriptedModel(call("get_weather", city="Lahore", units="F"), {"text": "Sorry."})
    run_agent(model, "Weather?")
    assert "takes ['city']" in model.seen[1]["functionResponse"]["response"]["error"]


def test_max_steps_stops_a_loop():
    model = ScriptedModel(*[call("add", a=1, b=1)] * 10)
    assert run_agent(model, "Keep adding", max_steps=3) == "stopped after 3 steps without an answer"
