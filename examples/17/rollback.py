import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE credits (user TEXT PRIMARY KEY, amount INTEGER CHECK (amount >= 0))")
conn.execute("INSERT INTO credits VALUES ('ali', 5), ('sara', 0)")
conn.commit()

try:
    with conn:                                      # both changes, or neither
        conn.execute("UPDATE credits SET amount = amount + 3 WHERE user = 'sara'")
        conn.execute("UPDATE credits SET amount = amount - 9 WHERE user = 'ali'")      # breaks the CHECK
except sqlite3.IntegrityError as e:
    print("rolled back:", e)
print(conn.execute("SELECT * FROM credits").fetchall())
