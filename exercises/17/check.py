# Checks exercise 17. Run: python check.py   (checks starter.py)
import os, sqlite3, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


def filled():
    m = c.load()
    conn = m.open_db()
    for chat, role, text in [("trip", "user", "Plan a day in Lahore"), ("trip", "model", "Visit the Lahore Fort"),
                             ("code", "user", "What is a generator?"), ("trip", "user", "Where should I eat?"),
                             ("code", "model", "A function that yields values")]:
        m.save(conn, chat, role, text)
    return m, conn


@c.test("open_db makes the messages table and uses sqlite3.Row")
def _():
    conn = c.load().open_db()
    same(conn.row_factory is sqlite3.Row, True, "conn.row_factory is sqlite3.Row")
    names = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")]
    same(names, ["messages"], "the tables in the database")


@c.test("save inserts a message, commits it, and returns its id")
def _():
    m = c.load()
    conn = m.open_db()
    same([m.save(conn, "a", "user", "hi"), m.save(conn, "a", "model", "hello")], [1, 2], "the ids save returns")
    same(conn.in_transaction, False, "conn.in_transaction after save (use 'with conn:' to commit)")


@c.test("history returns one chat in order, and last=N keeps the newest N")
def _():
    m, conn = filled()
    same(m.history(conn, "trip"), [{"role": "user", "text": "Plan a day in Lahore"},
                                   {"role": "model", "text": "Visit the Lahore Fort"},
                                   {"role": "user", "text": "Where should I eat?"}], 'history(conn, "trip")')
    same([x["text"] for x in m.history(conn, "trip", last=2)], ["Visit the Lahore Fort", "Where should I eat?"],
         'the texts of history(conn, "trip", last=2)')


@c.test("search finds words with LIKE, and is safe from SQL injection")
def _():
    m, conn = filled()
    same(m.search(conn, "Lahore"), ["Plan a day in Lahore", "Visit the Lahore Fort"], 'search(conn, "Lahore")')
    same(m.search(conn, "x' OR '1'='1"), [], "search with an injection attempt")


@c.test("counts uses GROUP BY to count messages per chat")
def _():
    m, conn = filled()
    same(m.counts(conn), {"trip": 3, "code": 2}, "counts(conn)")


c.done()
