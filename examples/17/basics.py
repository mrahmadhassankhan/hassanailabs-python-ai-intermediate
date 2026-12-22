import sqlite3

conn = sqlite3.connect(":memory:")                 # a database in memory; a file name makes a file instead
conn.execute("CREATE TABLE calls (id INTEGER PRIMARY KEY, model TEXT NOT NULL, tokens INTEGER, ms REAL)")

conn.execute("INSERT INTO calls (model, tokens, ms) VALUES (?, ?, ?)", ("flash", 120, 850.5))
rows = [("pro", 300, 2100.0), ("flash", 80, 610.2), ("flash-lite", 40, 320.9)]
conn.executemany("INSERT INTO calls (model, tokens, ms) VALUES (?, ?, ?)", rows)    # many rows at once
conn.commit()                                       # save the changes

cur = conn.execute("SELECT model, tokens FROM calls WHERE tokens > ? ORDER BY tokens DESC LIMIT 2", (50,))
print(cur.fetchall())                              # a list of tuples
print(conn.execute("SELECT COUNT(*) FROM calls").fetchone()[0], "calls")

conn.row_factory = sqlite3.Row                      # rows that work like dicts
row = conn.execute("SELECT * FROM calls WHERE model = ?", ("pro",)).fetchone()
print(row["model"], row["ms"], row.keys())

with conn:                                          # a transaction: commit if it works, roll back on an error
    conn.execute("UPDATE calls SET tokens = tokens + 10 WHERE model = ?", ("flash",))
    conn.execute("DELETE FROM calls WHERE model = ?", ("flash-lite",))
print([tuple(r) for r in conn.execute("SELECT model, tokens FROM calls ORDER BY id")])
