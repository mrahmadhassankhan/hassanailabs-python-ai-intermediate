# Bonus exercise 23: a streaming chat in the terminal

With the practice server running, write a loop that reads a question with `input("You: ")`, streams the answer with
your `stream_text`, printing each piece with `print(piece, end="", flush=True)`, and keeps the whole conversation in
a list. Ctrl+C during an answer stops only that answer (catch `KeyboardInterrupt`), and an empty question ends the
program. After each answer, print the time to the first piece.

A solution is in `bonus-solution.py`.
