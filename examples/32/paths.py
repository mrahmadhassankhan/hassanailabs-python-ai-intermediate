from pathlib import Path

NOTES = Path("notes").resolve()


def read_note_unsafe(name):
    return (NOTES / name).read_text()


def read_note(name):
    path = (NOTES / name).resolve()                      # .. and links are worked out first
    if not path.is_relative_to(NOTES):
        raise ValueError(f"{name!r} is outside the notes folder")
    return path.read_text()


print(read_note("refunds.md"), end="")
print(read_note_unsafe("../server_secrets.txt"), end="")   # path traversal
try:
    read_note("../server_secrets.txt")
except ValueError as e:
    print("refused:", e)
