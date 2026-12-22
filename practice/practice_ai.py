"""A PRACTICE server that answers like Google's Gemini API, for learning with no key and no internet.

It is NOT an AI. Its answers come from simple, fixed rules, so the code you write against it works the same
with the real Gemini API: only the address and the key change.

Run it in its own terminal:   python practice/practice_ai.py
Then point your code at:      http://localhost:8765   (set AI_BASE_URL=http://localhost:8765)

What it understands, for any model name:
  POST /v1beta/models/<model>:generateContent        one answer
  POST /v1beta/models/<model>:streamGenerateContent  the same answer in pieces (add ?alt=sse)
  POST /v1beta/models/<model>:countTokens            {"totalTokens": n}
  POST /v1beta/models/<model>:embedContent           {"embedding": {"values": [...]}} from practice/embedder.py
  POST /v1beta/models/<model>:batchEmbedContents     one embedding per request
  GET  /v1beta/models                                the list of practice models
Rules for answers:
- a question -> "(practice answer) You asked: ..."
- "my name is X" earlier in the conversation, then "what is my name?" -> "Your name is X."
- "summarise" -> the first sentences of the text, marked as a practice summary
- "Labels: a, b, c" -> one label, picked by keywords (JSON when JSON output or a responseSchema is asked for)
- "Context:" -> quotes the best matching line of the context, or says "I don't know"
- tools (functionDeclarations) -> asks to call the tool whose name or description matches the question;
  after a functionResponse it answers with the tool's result
Test switches you can put in a prompt:
- "[practice:busy-N]"  answers 429 (too many requests) N times for that prompt, then works
- "[practice:slow-S]"  waits S seconds before answering (for timeout lessons)
- "[practice:error-500]" answers 500 once for that prompt
Requests must send a key in the x-goog-api-key header or ?key= (any text works here).
"""
import json
import os
import re
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from embedder import embed  # noqa: E402

PORT = int(os.environ.get("PRACTICE_PORT", "8765"))
KEYWORDS = {
    "billing": ["refund", "money", "pay", "card", "charge", "invoice", "price", "bill"],
    "shipping": ["order", "parcel", "delivery", "deliver", "late", "ship", "track", "arrive"],
    "account": ["password", "login", "log in", "account", "sign in", "email address"],
    "positive": ["love", "great", "thanks", "thank", "excellent", "happy", "good"],
    "negative": ["hate", "bad", "terrible", "angry", "worst", "broken", "awful"],
}
STOP = {"the", "a", "an", "is", "of", "to", "in", "and", "what", "how", "do", "i", "my", "me", "for", "are", "it"}
seen = {}
lock = threading.Lock()


def tokens(text):
    return max(1, len(text) // 4)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP


def count(key):
    with lock:
        seen[key] = seen.get(key, 0) + 1
        return seen[key]


def pick_tool(tools, question):
    best, score = None, 0
    for t in tools:
        for f in t.get("functionDeclarations", []):
            name_words = set(f["name"].lower().replace("_", " ").split())
            common = len((name_words | words(f.get("description", ""))) & words(question))
            if common > score:
                best, score = f, common
    return best


def tool_args(fn, question):
    props = (fn.get("parameters") or {}).get("properties", {})
    numbers = re.findall(r"-?\d+(?:\.\d+)?", question)
    quoted = re.findall(r'"([^"]+)"', question)
    caps = [w for w in re.findall(r"\b[A-Z][a-z]+\b", question)][1:] or re.findall(r"\b[A-Z][a-z]+\b", question)
    after = re.findall(r"\b(?:in|for|of|about|to)\s+([A-Za-z]+)", question)
    args = {}
    for name, spec in props.items():
        kind = spec.get("type", "string").lower()
        if kind in ("number", "integer") and numbers:
            value = numbers.pop(0)
            args[name] = int(float(value)) if kind == "integer" else float(value)
        elif kind == "string":
            text = (quoted or after or caps or [question])[0]
            for pool in (quoted, after, caps):
                if pool and pool[0] == text:
                    pool.pop(0)
            args[name] = text
    return args


def answer(contents, system, want_json, tools):
    texts = [p.get("text", "") for c in contents for p in c.get("parts", []) if "text" in p]
    parts = [p for c in contents for p in c.get("parts", [])]
    if parts and "functionResponse" in parts[-1]:
        r = parts[-1]["functionResponse"]
        return {"text": f"(practice answer) The {r['name']} tool says: {json.dumps(r.get('response'))}"}
    last = texts[-1] if texts else ""
    if tools:
        fn = pick_tool(tools, last)
        if fn:
            return {"functionCall": {"name": fn["name"], "args": tool_args(fn, last)}}
    full = (system + "\n" if system else "") + last
    low = full.lower()

    labels = re.search(r"labels?:\s*([^\n]+)", full, re.IGNORECASE)
    if labels:
        options = [x.strip().strip(".").lower() for x in re.split(r",|\bor\b", labels.group(1)) if x.strip()]
        message = full.split("Message:")[-1].lower() if "Message:" in full else last.lower()
        pick = next((o for o in options if any(k in message for k in KEYWORDS.get(o, []))), None)
        pick = pick or ("other" if "other" in options else options[-1])
        if want_json:
            return {"text": json.dumps({"label": pick, "confidence": 0.9 if pick != "other" else 0.4})}
        return {"text": f"Label: {pick}"}

    if "context:" in low:
        context = re.split(r"context:", full, flags=re.IGNORECASE)[1]
        question = re.split(r"question:", context, flags=re.IGNORECASE)
        context, question = question[0], (question[1] if len(question) > 1 else last)
        best, score = None, 0
        for line in context.strip().splitlines():
            common = len(words(line) & words(question))
            if common > score:
                best, score = line.strip(), common
        if not best:
            return {"text": "(practice answer) I don't know: the notes do not say."}
        return {"text": f"(practice answer) The notes say: {best}"}

    if "summar" in low:
        if re.search(r"text:\s*", last, re.IGNORECASE):
            body = re.split(r"text:\s*", last, flags=re.IGNORECASE)[-1]
        else:
            body = last.split(":", 1)[1] if ":" in last[:80] else last
        body = re.sub(r"</?[A-Za-z_]+>", " ", body)              # fences like <email> are not part of the text
        limit = re.search(r"(\d+)\s+sentences?", low)
        n = int(limit.group(1)) if limit else 2
        return {"text": "(practice summary) " + " ".join(sentences(body)[:n])}

    if want_json:
        return {"text": json.dumps({"answer": f"(practice answer) You asked: {last}"})}
    history = " ".join(texts[:-1]).lower()
    name = re.search(r"my name is (\w+)", history)
    if name and "my name" in last.lower():
        return {"text": f"Your name is {name.group(1).capitalize()}."}
    if re.search(r"\b(hello|hi|hey)\b", last.lower()):
        return {"text": "Hello! I am a practice model. Ask me anything."}
    user_turns = sum(1 for c in contents if c.get("role", "user") == "user")
    seen_note = f" (I can see {user_turns} of your messages.)" if user_turns > 1 else ""
    return {"text": f"(practice answer) You asked: {last}{seen_note}"}


def pieces(text):
    """Split an answer into small pieces, the way a streaming model sends it."""
    return re.findall(r"\S+\s*", text) or [text]


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):          # keep the terminal quiet
        pass

    def send(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=UTF-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def error(self, status, message, kind):
        self.send(status, {"error": {"code": status, "message": message, "status": kind}})

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/v1beta/models":
            return self.send(200, {"models": [{"name": "models/practice"}, {"name": "models/practice-embedding"}]})
        if url.path == "/hello":
            name = parse_qs(url.query).get("name", ["world"])[0]
            return self.send(200, {"greeting": f"Hello, {name}!"})
        self.error(404, f"Nothing at {url.path}", "NOT_FOUND")

    def do_POST(self):
        url = urlparse(self.path)
        action = url.path.rsplit(":", 1)[-1] if ":" in url.path else ""
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b""
        if action not in ("generateContent", "streamGenerateContent", "countTokens", "embedContent",
                          "batchEmbedContents"):
            return self.error(404, f"Nothing at {url.path}", "NOT_FOUND")
        if not (self.headers.get("x-goog-api-key") or parse_qs(url.query).get("key")):
            return self.error(401, "Practice server: send any key in the x-goog-api-key header.", "UNAUTHENTICATED")
        try:
            data = json.loads(raw or b"{}")
        except ValueError:
            return self.error(400, "Invalid JSON payload received.", "INVALID_ARGUMENT")
        if action == "embedContent":
            text = " ".join(p.get("text", "") for p in (data.get("content") or {}).get("parts", []))
            return self.send(200, {"embedding": {"values": embed(text)}})
        if action == "batchEmbedContents":
            out = [{"values": embed(" ".join(p.get("text", "") for p in r.get("content", {}).get("parts", [])))}
                   for r in data.get("requests", [])]
            return self.send(200, {"embeddings": out})
        contents = data.get("contents")
        if not isinstance(contents, list):
            return self.error(400, "Invalid request: the body needs a 'contents' list.", "INVALID_ARGUMENT")
        text = json.dumps(contents)
        if action == "countTokens":
            return self.send(200, {"totalTokens": tokens(text)})
        busy = re.search(r"\[practice:busy-(\d+)\]", text)
        if busy and count("busy" + text) <= int(busy.group(1)):
            return self.error(429, "Practice limit: too many requests, try again soon.", "RESOURCE_EXHAUSTED")
        if "[practice:error-500]" in text and count("500" + text) == 1:
            return self.error(500, "Practice server: an internal error happened, please retry.", "INTERNAL")
        slow = re.search(r"\[practice:slow-(\d+(?:\.\d+)?)\]", text)
        if slow:
            time.sleep(float(slow.group(1)))
        system = " ".join(p.get("text", "") for p in (data.get("systemInstruction") or {}).get("parts", []))
        config = data.get("generationConfig") or {}
        want_json = config.get("responseMimeType") == "application/json" or "responseSchema" in config
        part = answer(contents, system, want_json, data.get("tools") or [])
        prompt_tokens = tokens(system + text)
        out_tokens = tokens(json.dumps(part))
        usage = {"promptTokenCount": prompt_tokens, "candidatesTokenCount": out_tokens,
                 "totalTokenCount": prompt_tokens + out_tokens}
        if action == "generateContent":
            return self.send(200, {
                "candidates": [{"content": {"role": "model", "parts": [part]}, "finishReason": "STOP"}],
                "usageMetadata": usage, "modelVersion": "practice"})
        # streaming: server-sent events, one small piece of the answer per event
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Connection", "close")
        self.end_headers()
        bits = pieces(part["text"]) if "text" in part else [None]
        for i, bit in enumerate(bits):
            chunk = {"candidates": [{"content": {"role": "model", "parts": [{"text": bit} if bit is not None else part]}}],
                     "modelVersion": "practice"}
            if i == len(bits) - 1:
                chunk["candidates"][0]["finishReason"] = "STOP"
                chunk["usageMetadata"] = usage
            try:
                self.wfile.write(b"data: " + json.dumps(chunk).encode() + b"\r\n\r\n")
                self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                return
            time.sleep(0.05)
        self.close_connection = True


def start_in_thread(port=0):
    """Start the server in the background (used by the exercise checks). Returns (server, base_url)."""
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    server.daemon_threads = True
    print(f"Practice AI server on http://localhost:{PORT} (not an AI). Press Ctrl+C to stop.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
