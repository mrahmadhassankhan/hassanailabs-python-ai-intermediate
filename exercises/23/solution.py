# Exercise 23: stream a model's reply piece by piece
# A solution. Run: python check.py solution.py
import json
import time


def parse_sse(lines):
    """Each "data: {...}" line, parsed."""
    for line in lines:
        if line.startswith("data: "):
            yield json.loads(line.removeprefix("data: "))


def chunk_text(chunk):
    """The text in one chunk."""
    candidates = chunk.get("candidates") or []
    if not candidates:
        return ""
    return "".join(part.get("text", "") for part in candidates[0]["content"]["parts"])


def stream_text(client, prompt):
    """The reply, piece by piece, as it arrives."""
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    with client.stream("POST", "/models/practice:streamGenerateContent?alt=sse", json=body) as r:
        r.raise_for_status()
        for chunk in parse_sse(r.iter_lines()):
            text = chunk_text(chunk)
            if text:
                yield text


def show(pieces, write):
    """Show each piece at once, and keep the whole answer."""
    kept = []
    for piece in pieces:
        write(piece)
        kept.append(piece)
    return "".join(kept)


def time_to_first(pieces):
    """(seconds to the first piece, whole text)"""
    start = time.perf_counter()
    first = None
    kept = []
    for piece in pieces:
        if first is None:
            first = time.perf_counter() - start
        kept.append(piece)
    return first, "".join(kept)
