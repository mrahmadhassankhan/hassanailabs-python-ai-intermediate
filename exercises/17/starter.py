# Exercise 17: a chat history store in SQLite
# Replace each "raise NotImplementedError". Run: python check.py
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
    """Connect to path, set row_factory to sqlite3.Row, run SCHEMA with executescript, and return the connection."""
    raise NotImplementedError


def save(conn, chat, role, text):
    """Insert one message with ? placeholders, inside "with conn:" so it is committed. Return the new row's id."""
    raise NotImplementedError


def history(conn, chat, last=None):
    """The messages of one chat, oldest first, as [{"role": ..., "text": ...}, ...].
    With last=N, only the N newest messages (still oldest first)."""
    raise NotImplementedError


def search(conn, word):
    """The texts of all messages that contain word (any chat), in id order. Use LIKE with a ? placeholder:
    the value is "%" + word + "%". Never put word into the SQL string itself."""
    raise NotImplementedError


def counts(conn):
    """{chat: number of messages} for every chat, using GROUP BY."""
    raise NotImplementedError
