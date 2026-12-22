# Checks exercise 3. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("ChatModel is abstract: ChatModel() raises TypeError")
def _():
    try:
        c.load().ChatModel()
    except TypeError:
        pass
    else:
        raise AssertionError("ChatModel() should raise TypeError, because complete is abstract")


@c.test("EchoModel answers through ask()")
def _():
    m = c.load().EchoModel()
    same(m.ask("  what   is RAG? "), "echo: what is RAG?", "EchoModel().ask('  what   is RAG? ')")
    same(isinstance(m, c.load().ChatModel), True, "isinstance(EchoModel(), ChatModel)")


@c.test("OfflineModel raises ConnectionError('offline')")
def _():
    try:
        c.load().OfflineModel().ask("hi")
    except ConnectionError as e:
        same(str(e), "offline", "the error message")
    else:
        raise AssertionError("OfflineModel().ask('hi') should raise ConnectionError")


@c.test("the registry knows 'echo' and 'offline', and make() builds new objects")
def _():
    mod = c.load()
    same(sorted(mod.ChatModel.registry), ["echo", "offline"], "sorted(ChatModel.registry)")
    a, b = mod.make("echo"), mod.make("echo")
    same(type(a).__name__, "EchoModel", "type(make('echo')).__name__")
    same(a is b, False, "make('echo') is make('echo') (each call needs a NEW object)")


@c.test("FallbackModel skips an offline model and uses the next one")
def _():
    mod = c.load()
    f = mod.FallbackModel([mod.OfflineModel(), mod.EchoModel()])
    same(f.ask("hello"), "echo: hello", "the fallback's answer")
    same(issubclass(mod.FallbackModel, mod.ChatModel), True, "issubclass(FallbackModel, ChatModel)")


@c.test("FallbackModel raises RuntimeError when every model is offline")
def _():
    mod = c.load()
    try:
        mod.FallbackModel([mod.OfflineModel(), mod.OfflineModel()]).ask("hi")
    except RuntimeError as e:
        same(str(e), "all models failed", "the error message")
    else:
        raise AssertionError("it should raise RuntimeError('all models failed')")


c.done()
