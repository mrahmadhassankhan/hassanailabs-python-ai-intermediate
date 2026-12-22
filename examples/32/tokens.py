import hashlib
import secrets

token = secrets.token_urlsafe(32)                # a random token for a client of your API
print("token:      ", token[:12] + "...", len(token), "characters")
print("check:      ", secrets.compare_digest(token, token), secrets.compare_digest(token, "guess"))

prompt = "Summarise the refund policy."
print("fingerprint:", hashlib.sha256(prompt.encode()).hexdigest()[:16])   # the same text, the same fingerprint
print("fingerprint:", hashlib.sha256(prompt.encode()).hexdigest()[:16])
