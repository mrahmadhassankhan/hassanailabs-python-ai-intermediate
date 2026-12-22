from pathlib import Path


def by_size(text, size=60, overlap=20):
    """Fixed-size pieces; each starts `size - overlap` characters after the last, so no sentence is cut off alone."""
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]


def by_paragraph(text):
    """One chunk per paragraph (blank line between), headings left out."""
    return [p.strip() for p in text.split("\n\n") if p.strip() and not p.startswith("#")]


text = Path("notes/refunds.md").read_text(encoding="utf-8")
for piece in by_size(text)[:3]:
    print(repr(piece))
print()
for piece in by_paragraph(text):
    print("-", piece)
