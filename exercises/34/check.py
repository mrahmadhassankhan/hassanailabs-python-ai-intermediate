# Checks exercise 34. Run: python check.py   (checks starter.py; starts the practice server by itself)
import os, sys
import httpx
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
URL = practice_server()


class ScriptedModel:
    """A fake model: it returns the parts it was given, in order, and remembers what it received."""
    def __init__(self, *parts):
        self.parts, self.seen = list(parts), []

    def __call__(self, contents, declarations):
        self.seen.append(contents[-1]["parts"][0])
        return self.parts.pop(0)


def practice(contents, declarations):
    r = httpx.post(URL + "/v1beta/models/practice:generateContent", headers={"x-goog-api-key": "k"},
                   json={"contents": contents, "tools": [{"functionDeclarations": declarations}]})
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]


def call(name, **args):
    return {"functionCall": {"name": name, "args": args}}


@c.test("@tool registers both tools")
def _():
    same(sorted(c.load().TOOLS), ["convert", "word_count"], "sorted(TOOLS)")


@c.test("declaration describes a function from its signature")
def _():
    m = c.load()
    same(m.declaration(m.convert), {"name": "convert", "description": "Convert an amount of money with an exchange rate.",
                                    "parameters": {"type": "OBJECT", "properties": {"amount": {"type": "NUMBER"}, "rate": {"type": "NUMBER"}},
                                                   "required": ["amount", "rate"]}}, "declaration(convert)")


@c.test("check_call refuses unknown tools, wrong arguments and wrong types")
def _():
    m = c.load()
    same(m.check_call({"name": "convert", "args": {"amount": 10, "rate": 0.5}}), None, "convert(amount=10, rate=0.5)")
    for bad in [{"name": "send_money", "args": {"to": "x"}}, {"name": "convert", "args": {"amount": 1}},
                {"name": "word_count", "args": {"text": 5}}]:
        same(isinstance(m.check_call(bad), str), True, f"a reason for {bad}")


@c.test("run_tool returns a result or an error, never a crash")
def _():
    m = c.load()
    same(m.run_tool({"name": "word_count", "args": {"text": "one two three"}}), {"result": 3}, "word_count")
    same(m.run_tool({"name": "convert", "args": {"amount": 10, "rate": -1}}), {"error": "the rate must be positive"}, "convert with a bad rate")
    same("error" in m.run_tool({"name": "delete_all", "args": {}}), True, "an error for delete_all")


@c.test("run_agent loops: tool calls, answers, and max_steps")
def _():
    m = c.load()
    model = ScriptedModel(call("word_count", text="a b"), {"text": "Two words."})
    same(m.run_agent(model, "How many words?"), "Two words.", "the answer after one tool call")
    same(model.seen[1], {"functionResponse": {"name": "word_count", "response": {"result": 2}}}, "what the model received")
    same(m.run_agent(ScriptedModel(*[call("word_count", text="x")] * 9), "Loop"), "stopped: too many steps", "a model that never stops")
    answer = m.run_agent(practice, 'Count the words in "the cat sat"')
    same(answer, '(practice answer) The word_count tool says: {"result": 3}', "the agent with the practice model")


c.done()
