import unicodedata
from pathlib import Path

text = "Café, سلام"
data = text.encode("utf-8")                          # str -> bytes
print(len(text), "characters,", len(data), "bytes:", data[:6])
print(data.decode("utf-8"))                          # bytes -> str

Path("hello.txt").write_text(text, encoding="utf-8")  # always say the encoding
print(Path("hello.txt").read_text(encoding="utf-8"))
with open("hello.txt", "rb") as f:                    # "rb": read bytes, no decoding
    print(f.read(4))

try:
    data.decode("ascii")
except UnicodeDecodeError as e:
    print("UnicodeDecodeError:", e.reason, "at byte", e.start)

a, b = "Caf\u00e9", "Cafe\u0301"                       # é as one character, or e plus an accent
print(a == b, len(a), len(b))
print(unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b))
Path("hello.txt").unlink()
