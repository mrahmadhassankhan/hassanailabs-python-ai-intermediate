import sqlite3
from pathlib import Path

DB = Path("chats.db")
DB.unlink(missing_ok=True)                          # start fresh for this demo
conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row
conn.executescript("""
CREATE TABLE conversations (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE messages (
    id INTEGER PRIMARY KEY,
    conversation_id INTEGER NOT NULL REFERENCES conversations(id),
    role TEXT CHECK (role IN ('user', 'model')),
    text TEXT NOT NULL
);
CREATE INDEX idx_messages_conversation ON messages(conversation_id);
""")


def new_conversation(title):
    with conn:
        return conn.execute("INSERT INTO conversations (title) VALUES (?)", (title,)).lastrowid


def add(conversation_id, role, text):
    with conn:
        conn.execute("INSERT INTO messages (conversation_id, role, text) VALUES (?, ?, ?)", (conversation_id, role, text))


def history(conversation_id):
    """The messages of one conversation, oldest first, in the shape Gemini's "contents" wants."""
    rows = conn.execute("SELECT role, text FROM messages WHERE conversation_id = ? ORDER BY id", (conversation_id,))
    return [{"role": r["role"], "parts": [{"text": r["text"]}]} for r in rows]


c1 = new_conversation("Trip to Lahore")
add(c1, "user", "Plan a day in Lahore")
add(c1, "model", "Start at Badshahi Mosque, then the Lahore Fort.")
c2 = new_conversation("Python help")
add(c2, "user", "What is a generator?")
add(c1, "user", "And where should I eat?")

print(history(c1)[-1])
for r in conn.execute("""SELECT c.title, COUNT(m.id) AS n FROM conversations c
                         JOIN messages m ON m.conversation_id = c.id GROUP BY c.id ORDER BY n DESC"""):
    print(r["title"], r["n"])
conn.close()
print(DB.exists(), DB.stat().st_size, "bytes")
