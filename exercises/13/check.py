# Checks exercise 13. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("load_provider imports providers.<name> by its name and returns a Provider")
def _():
    m = c.load()
    same(m.load_provider("echo").reply("hi"), "echo: hi", 'load_provider("echo").reply("hi")')
    same(m.load_provider("shout").reply("hi"), "HI!", 'load_provider("shout").reply("hi")')


@c.test("is_loaded looks in sys.modules")
def _():
    m = c.load()
    m.load_provider("echo")
    same(m.is_loaded("providers.echo"), True, 'is_loaded("providers.echo") after loading it')
    same(m.is_loaded("providers.nothing_here"), False, 'is_loaded("providers.nothing_here")')


@c.test("public_names uses __all__ when there is one, otherwise names without _")
def _():
    m = c.load()
    import importlib, types
    same(m.public_names(importlib.import_module("providers.shout")), ["Provider"], "public_names(providers.shout)")
    fake = types.ModuleType("fake")
    fake.ask, fake.Model, fake._secret = 1, 2, 3
    same(m.public_names(fake), ["Model", "ask"], "public_names of a module with ask, Model and _secret")


@c.test("read_env skips comments and empty lines, and splits at the first =")
def _():
    m = c.load()
    text = "# my settings\n\nAI_MODEL = gemini-2.5-flash\nSYSTEM=Answer in one line=short\n"
    same(m.read_env(text), {"AI_MODEL": "gemini-2.5-flash", "SYSTEM": "Answer in one line=short"}, "read_env(...)")


@c.test("settings gives the model and a float temperature, with defaults")
def _():
    m = c.load()
    same(m.settings({}), {"model": "practice", "temperature": 0.7}, "settings({})")
    same(m.settings({"AI_MODEL": "x", "AI_TEMPERATURE": "0.2"}), {"model": "x", "temperature": 0.2},
         "settings with AI_MODEL x and AI_TEMPERATURE 0.2")


c.done()
