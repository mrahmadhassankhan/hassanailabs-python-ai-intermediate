import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE notes (user TEXT, text TEXT)")
conn.executemany("INSERT INTO notes VALUES (?, ?)", [("ali", "my plan"), ("sara", "sara's secret")])

name = "nobody' OR '1'='1"                         # what an attacker types as their name

query = f"SELECT text FROM notes WHERE user = '{name}'"          # NEVER build SQL with an f-string
print(query)
print("f-string:", conn.execute(query).fetchall())

safe = conn.execute("SELECT text FROM notes WHERE user = ?", (name,)).fetchall()   # ? keeps data as data
print("placeholder:", safe)
