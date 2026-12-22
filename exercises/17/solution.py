# Exercise 17: a chat history store in SQLite
# A solution. Run: python check.py solution.py
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    chat TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('user', 'model')),
    text TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_messages_chat ON messages(chat);
"""


def open_db(path=":memory:"):
    """Connect, use Row objects, and make the table."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def save(conn, chat, role, text):
    """Insert one message and return its id."""
    with conn:
        cur = conn.execute("INSERT INTO messages (chat, role, text) VALUES (?, ?, ?)", (chat, role, text))
    return cur.lastrowid


def history(conn, chat, last=None):
    """Oldest first; with last=N, only the newest N."""
    rows = conn.execute("SELECT role, text FROM messages WHERE chat = ? ORDER BY id", (chat,)).fetchall()
    if last is not None:
        rows = rows[-last:]
    return [{"role": r["role"], "text": r["text"]} for r in rows]


def search(conn, word):
    """Texts that contain word, safely."""
    rows = conn.execute("SELECT text FROM messages WHERE text LIKE ? ORDER BY id", ("%" + word + "%",))
    return [r["text"] for r in rows]


def counts(conn):
    """{chat: number of messages}"""
    rows = conn.execute("SELECT chat, COUNT(*) AS n FROM messages GROUP BY chat")
    return {r["chat"]: r["n"] for r in rows}
