# Checks exercise 19. Run: python check.py   (checks starter.py; starts the practice server by itself)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
URL = practice_server()


@c.test("make_client sets the base URL, the key header and the timeout")
def _():
    client = c.load().make_client(URL, "my-key", timeout=4.0)
    same(str(client.base_url), URL + "/v1beta/", "client.base_url")
    same(client.headers.get("x-goog-api-key"), "my-key", "the x-goog-api-key header")
    same(client.timeout.read, 4.0, "the read timeout")


@c.test("generate returns the model's text, and sends the system instruction")
def _():
    m = c.load()
    client = m.make_client(URL, "k")
    same(m.generate(client, "What is httpx?"), "(practice answer) You asked: What is httpx?", "generate(client, ...)")
    got = m.generate(client, "Message: my card was charged twice", system="Pick one of the labels: billing, bug, other")
    same(got, "Label: billing", "generate with the labels in the system instruction")


@c.test("count_tokens returns totalTokens")
def _():
    m = c.load()
    same(isinstance(m.count_tokens(m.make_client(URL, "k"), "Hello there"), int), True, "count_tokens(...) is an int")


@c.test("safe_generate turns errors into short strings")
def _():
    m = c.load()
    same(m.safe_generate(m.make_client(URL, ""), "hi"), "error 401", "safe_generate with no key")
    same(m.safe_generate(m.make_client(URL, "k", timeout=0.3), "hi [practice:slow-1]"), "timeout", "safe_generate of a slow call")
    same(m.safe_generate(m.make_client("http://127.0.0.1:9", "k"), "hi"), "no connection", "safe_generate with no server")


@c.test("build_prompt fills the template")
def _():
    same(c.load().build_prompt("What is a URL?", audience="a child"),
         "Answer for a child in one sentence.\n\nQuestion: What is a URL?", "build_prompt(...)")


c.done()
