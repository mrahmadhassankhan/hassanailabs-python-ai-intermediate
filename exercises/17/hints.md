# Exercise 17 hints

1. `open_db`: `conn = sqlite3.connect(path)`, `conn.row_factory = sqlite3.Row`, `conn.executescript(SCHEMA)`, then
   `return conn`. `save`: inside `with conn:`, keep the cursor from `conn.execute("INSERT ... VALUES (?, ?, ?)", ...)`
   and return `cur.lastrowid`.
2. `history`: `SELECT role, text FROM messages WHERE chat = ? ORDER BY id`, then `fetchall()`. For `last`, slice the
   list with `rows[-last:]`. Turn each Row into a dict with `r["role"]` and `r["text"]`.
3. `search`: `WHERE text LIKE ?` with the value `("%" + word + "%",)`: the `%` signs belong in the value, not in the SQL.
   `counts`: `SELECT chat, COUNT(*) AS n FROM messages GROUP BY chat`, then a dict comprehension.
