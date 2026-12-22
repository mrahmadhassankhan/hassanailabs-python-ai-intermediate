# Checks exercise 11. Run: python check.py   (checks starter.py)
import json
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("AIError keeps a message and a status, and RateLimitError is always 429")
def _():
    m = c.load()
    e = m.AIError("bad", 400)
    same((str(e), e.status), ("bad", 400), "(str(e), e.status) for AIError('bad', 400)")
    r = m.RateLimitError("slow down", retry_after=2.5)
    same((str(r), r.status, r.retry_after), ("slow down", 429, 2.5), "(str, status, retry_after) of a RateLimitError")
    same(isinstance(r, m.AIError), True, "isinstance(RateLimitError(...), AIError)")


@c.test("error_from picks the right class")
def _():
    m = c.load()
    got = [type(m.error_from(s, "x")).__name__ for s in (429, 401, 403, 500, 503, 400)]
    same(got, ["RateLimitError", "AuthError", "AuthError", "ServerError", "ServerError", "AIError"],
         "the classes for 429, 401, 403, 500, 503, 400")
    same(m.error_from(403, "key").status, 403, "the status of error_from(403, 'key')")


@c.test("parse_reply returns JSON, and chains the cause when it is not JSON")
def _():
    m = c.load()
    same(m.parse_reply('{"label": "billing"}'), {"label": "billing"}, "parse_reply of a JSON text")
    try:
        m.parse_reply("Sure! {")
    except m.AIError as e:
        same(str(e), "reply was not JSON", "the message")
        same(type(e.__cause__).__name__, "JSONDecodeError", "the type of e.__cause__ (use raise ... from e)")
    else:
        raise AssertionError("parse_reply('Sure! {') should raise AIError")


@c.test("status_of asks forgiveness, not permission")
def _():
    m = c.load()
    same(m.status_of({"error": {"code": 429}}), 429, "status_of({'error': {'code': 429}})")
    same((m.status_of({"candidates": []}), m.status_of("oops")), (200, 200), "status_of of a reply and of a string")


@c.test("call_all returns all results when nothing fails")
def _():
    same(c.load().call_all([lambda: 1, lambda: 2]), [1, 2], "call_all([lambda: 1, lambda: 2])")


@c.test("call_all raises one ExceptionGroup with every AIError, after trying every call")
def _():
    m = c.load()
    done = []

    def fail(status):
        def call():
            done.append(status)
            raise m.error_from(status, f"failed with {status}")
        return call
    try:
        m.call_all([fail(429), lambda: done.append("ok"), fail(503)])
    except ExceptionGroup as g:
        same(str(g.message), "some calls failed", "the group's message")
        same([e.status for e in g.exceptions], [429, 503], "the statuses inside the group")
        same(done, [429, "ok", 503], "the calls that ran (all three must run)")
    else:
        raise AssertionError("call_all should raise an ExceptionGroup when calls fail")


c.done()
