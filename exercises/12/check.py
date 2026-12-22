# Checks exercise 12. Run: python check.py   (checks starter.py)
import logging
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
tmp = tempfile.mkdtemp()


def read(path):
    for h in logging.getLogger("ex12").handlers:
        h.flush()
    with open(path, encoding="utf-8") as f:
        return f.read()


@c.test("setup_logger writes formatted lines to the file, with one handler only")
def _():
    path = os.path.join(tmp, "a.log")
    log = c.load().setup_logger("ex12", path)
    c.load().setup_logger("ex12", path)
    log.debug("hello %s", "file")
    same(len(log.handlers), 1, "the number of handlers after calling setup_logger twice")
    same(read(path).splitlines()[-1], "DEBUG ex12: hello file", "the last line of the log file")


@c.test("RedactFilter hides the secret, even inside %s arguments")
def _():
    log = logging.getLogger("ex12.redact")
    log.propagate = False
    log.setLevel(logging.INFO)
    path = os.path.join(tmp, "b.log")
    h = logging.FileHandler(path, encoding="utf-8")
    h.setFormatter(logging.Formatter("%(message)s"))
    h.addFilter(c.load().RedactFilter("AIza-secret"))
    log.addHandler(h)
    log.info("url ?key=%s and again AIza-secret", "AIza-secret")
    h.flush()
    same(open(path, encoding="utf-8").read().strip(), "url ?key=[hidden] and again [hidden]", "the logged line")


@c.test("log_model_call logs one INFO line")
def _():
    path = os.path.join(tmp, "a.log")
    log = c.load().setup_logger("ex12", path)
    c.load().log_model_call(log, "practice", 42, 120)
    same(read(path).splitlines()[-1], "INFO ex12: model=practice tokens=42 ms=120", "the last line of the log file")


@c.test("safe_call returns the result, or None and an ERROR with the traceback")
def _():
    path = os.path.join(tmp, "a.log")
    m = c.load()
    log = m.setup_logger("ex12", path)
    same(m.safe_call(log, lambda: "ok"), "ok", "safe_call of a working call")
    same(m.safe_call(log, lambda: 1 / 0), None, "safe_call of a failing call")
    text = read(path)
    same(("ERROR ex12: call failed" in text, "ZeroDivisionError" in text), (True, True),
         "(the ERROR line is in the log, the traceback is in the log)")


@c.test("review: top_labels")
def _():
    same(c.load().top_labels(["billing", "other", "billing", "shipping", "billing", "other"], 2),
         [("billing", 3), ("other", 2)], "top_labels(..., 2)")


@c.test("review: batch_sizes")
def _():
    same((c.load().batch_sizes(5, 2), c.load().batch_sizes(0, 3)), ([2, 2, 1], []), "(batch_sizes(5, 2), batch_sizes(0, 3))")


c.done()
