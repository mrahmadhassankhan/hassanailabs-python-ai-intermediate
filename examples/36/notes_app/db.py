import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS chunks (id INTEGER PRIMARY KEY, source TEXT, text TEXT UNIQUE, vector BLOB);
CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, session TEXT, role TEXT, text TEXT,
                                     at TEXT DEFAULT CURRENT_TIMESTAMP);
"""


def open_db(path):
    db = sqlite3.connect(path, check_same_thread=False)
    db.executescript(SCHEMA)
    return db


def add_message(db, session, role, text):
    db.execute("INSERT INTO messages (session, role, text) VALUES (?, ?, ?)", (session, role, text))
    db.commit()


def history(db, session, limit=10):
    rows = db.execute("SELECT role, text FROM messages WHERE session = ? ORDER BY id DESC LIMIT ?", (session, limit))
    return list(reversed(rows.fetchall()))
