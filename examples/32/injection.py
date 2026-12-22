import sqlite3
import subprocess

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE chats (user TEXT, message TEXT)")
db.executemany("INSERT INTO chats VALUES (?, ?)", [("ali", "hi"), ("sara", "my secret plan")])
name = "ali' OR '1'='1"                                         # typed by an attacker
print("f-string:   ", db.execute(f"SELECT message FROM chats WHERE user = '{name}'").fetchall())
print("placeholder:", db.execute("SELECT message FROM chats WHERE user = ?", (name,)).fetchall())

filename = "notes.txt; echo HACKED"                            # typed by an attacker
print("shell=True: ", subprocess.run(f"echo counting {filename}", shell=True, capture_output=True, text=True).stdout.split("\n"))
print("a list:     ", subprocess.run(["echo", "counting", filename], capture_output=True, text=True).stdout.split("\n"))
