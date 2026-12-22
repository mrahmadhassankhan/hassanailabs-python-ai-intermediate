# Bonus 17: conversations and messages in two tables, with a JOIN and a transaction.
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.executescript("""
CREATE TABLE conversations (id INTEGER PRIMARY KEY, title TEXT NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE messages (id INTEGER PRIMARY KEY, conversation_id INTEGER NOT NULL REFERENCES conversations(id),
                       role TEXT NOT NULL, text TEXT NOT NULL);
""")


def new_chat(title, *texts):
    with conn:
        cid = conn.execute("INSERT INTO conversations (title) VALUES (?)", (title,)).lastrowid
        conn.executemany("INSERT INTO messages (conversation_id, role, text) VALUES (?, ?, ?)",
                         [(cid, "user" if i % 2 == 0 else "model", t) for i, t in enumerate(texts)])
    return cid


def list_chats(conn):
    return [dict(r) for r in conn.execute("""
        SELECT c.id, c.title, COUNT(m.id) AS messages,
               (SELECT text FROM messages WHERE conversation_id = c.id ORDER BY id DESC LIMIT 1) AS last
        FROM conversations c LEFT JOIN messages m ON m.conversation_id = c.id
        GROUP BY c.id ORDER BY c.id DESC""")]


def delete_chat(conn, cid):
    with conn:                                   # both deletes, or neither
        conn.execute("DELETE FROM messages WHERE conversation_id = ?", (cid,))
        conn.execute("DELETE FROM conversations WHERE id = ?", (cid,))


if __name__ == "__main__":
    a = new_chat("Trip", "Plan Lahore", "Start at the Fort")
    new_chat("Code", "What is SQL?")
    for row in list_chats(conn):
        print(row)
    delete_chat(conn, a)
    print([r["title"] for r in conn.execute("SELECT title FROM conversations")])
