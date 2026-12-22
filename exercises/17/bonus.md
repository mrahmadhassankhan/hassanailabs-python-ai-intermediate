# Bonus exercise 17: chats as two tables

Split the store into two tables, `conversations (id, title, created)` and `messages (id, conversation_id, role, text)`,
with `conversation_id REFERENCES conversations(id)`. Write `list_chats(conn)` that JOINs them and returns each title with
its number of messages and the text of its last message, newest conversation first. Then write `delete_chat(conn, id)`
that removes a conversation and its messages in ONE transaction.

A solution is in `bonus-solution.py`.
