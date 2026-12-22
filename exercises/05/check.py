# Checks exercise 5. Run: python check.py   (checks starter.py)
import os, subprocess, sys
import typing
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


def hints(fn):
    return {k: getattr(v, "__name__", str(v)) for k, v in typing.get_type_hints(fn).items()}


@c.test("mypy --strict finds no issues")
def _():
    r = subprocess.run([sys.executable, "-m", "mypy", "--strict", "--no-incremental", c.name],
                       cwd=c.dir, capture_output=True, text=True)
    if "No module named mypy" in r.stderr:
        raise AssertionError("mypy is not installed: run pip install mypy (inside your virtual environment)")
    if r.returncode != 0:
        errors = [l for l in r.stdout.splitlines() if ": error:" in l]
        raise AssertionError(f"mypy found {len(errors)} errors; the first is: {errors[0] if errors else r.stdout.strip()}")


@c.test("Message is a TypedDict with role and text")
def _():
    same(sorted(c.load().Message.__annotations__), ["role", "text"], "the keys of Message")


@c.test("make_message and last_user_text have the right hints")
def _():
    m = c.load()
    same(hints(m.make_message), {"role": "Role", "text": "str", "return": "Message"},
         "the hints of make_message")
    same(hints(m.last_user_text)["return"], "str | None", "the return hint of last_user_text")


@c.test("last_user_text returns None when no user spoke")
def _():
    m = c.load()
    msgs = [m.make_message("user", "hi"), m.make_message("model", "hello")]
    same(m.last_user_text(msgs), "hi", "last_user_text of [user hi, model hello]")
    same(m.last_user_text([m.make_message("model", "hello")]), None, "last_user_text with only a model message")


@c.test("Model is a Protocol with generate(prompt: str) -> str, and ask_all uses it")
def _():
    m = c.load()
    same(getattr(m.Model, "_is_protocol", False), True, "whether Model is a Protocol")
    same(hints(m.Model.generate), {"prompt": "str", "return": "str"}, "the hints of generate")

    class Echo:
        def generate(self, prompt):
            return prompt.upper()
    same(m.ask_all(Echo(), ["hi", "ok"]), {"hi": "HI", "ok": "OK"}, "ask_all(Echo(), ['hi', 'ok'])")


@c.test("first is generic (def first[T](...))")
def _():
    m = c.load()
    same(len(getattr(m.first, "__type_params__", ())), 1, "the number of type parameters of first")
    same((m.first([5, 6], 0), m.first([], "none")), (5, "none"), "(first([5, 6], 0), first([], 'none'))")


c.done()
