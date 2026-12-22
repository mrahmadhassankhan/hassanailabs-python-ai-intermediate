# Checks exercise 33. Run: python check.py   (checks starter.py; starts the practice server by itself)
import os, sqlite3, sys
import httpx
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
URL = practice_server()
HERE = os.path.dirname(os.path.abspath(__file__))


@c.test("load_tickets cleans, de-duplicates and sorts the tickets")
def _():
    df = c.load().load_tickets(os.path.join(HERE, "tickets.csv"))
    same(df["id"].tolist(), ["A1", "A3", "A4", "A5"], "the ids")
    same(df["text"].tolist()[0], "I was charged twice this month", "the first text")
    same(df.index.tolist(), [0, 1, 2, 3], "the index")


@c.test("parse_triage accepts a valid reply and refuses the rest")
def _():
    m = c.load()
    t = m.parse_triage('{"label": "billing", "confidence": 0.9}')
    same((t.label, t.confidence), ("billing", 0.9), "the parsed reply")
    for bad in ['{"label": "refund", "confidence": 0.9}', '{"label": "billing", "confidence": 2}', "billing"]:
        same(m.parse_triage(bad), None, f"parse_triage({bad!r})")


@c.test("classify asks in JSON mode and returns a Triage")
def _():
    with httpx.Client(base_url=URL, headers={"x-goog-api-key": "k"}) as client:
        t = c.load().classify(client, "The parcel never arrived")
        same((t.label, t.confidence), ("shipping", 0.9), "classify of a parcel ticket")
        t = c.load().classify(client, "What time do you open on Sunday?")
        same((t.label, t.confidence), ("other", 0.4), "classify of a ticket with no label")


@c.test("save stores one row per ticket, and marks low confidence for review")
def _():
    m = c.load()
    db = sqlite3.connect(":memory:")
    m.save(db, "A1", m.Triage(label="billing", confidence=0.9))
    m.save(db, "A5", None)
    m.save(db, "A1", m.Triage(label="billing", confidence=0.95))
    same(db.execute("SELECT * FROM triage ORDER BY id").fetchall(),
         [("A1", "billing", 0.95, 0), ("A5", "other", 0.0, 1)], "the rows after saving A1 twice and A5 once")


@c.test("report groups the labels")
def _():
    m = c.load()
    db = sqlite3.connect(":memory:")
    for i, (label, conf) in enumerate([("billing", 0.9), ("billing", 0.7), ("other", 0.4)]):
        m.save(db, f"X{i}", m.Triage(label=label, confidence=conf))
    r = m.report(db)
    same(r.index.tolist(), ["billing", "other"], "the labels, most tickets first")
    same(r["tickets"].tolist(), [2, 1], "tickets")
    same([round(x, 2) for x in r["mean_confidence"]], [0.8, 0.4], "mean_confidence")
    same(r["needs_review"].tolist(), [0, 1], "needs_review")


c.done()
