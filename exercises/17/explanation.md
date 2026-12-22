# Exercise 17 explained

An AI chat app must remember conversations between requests and restarts; a SQLite file does that with no server.
Each message is a row with its chat, role and text, and `ORDER BY id` gives the history in the order it happened,
ready to send to the model as `contents`.

Every value goes in through a `?` placeholder. sqlite3 then sends the SQL and the values separately, so a value can
never change the query: the injection text is just a word that no message contains. Building SQL with an f-string
lets a user rewrite your query.

`with conn:` is a transaction: it commits when the block ends and rolls back on an error, so a crash never leaves a
half-saved message. The index on `chat` keeps `WHERE chat = ?` fast when there are thousands of chats.

`history(last=N)` keeps the context window small: send only the newest messages. Another way is SQL itself:
`ORDER BY id DESC LIMIT ?`, then reverse the list in Python; that reads fewer rows from a big table.
