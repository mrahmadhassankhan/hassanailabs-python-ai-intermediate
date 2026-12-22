import os

BASE_URL = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")   # one setting switches servers
KEY = os.getenv("GEMINI_API_KEY", "")
MODEL = os.getenv("AI_MODEL", "gemini-2.5-flash")

if not KEY:
    raise SystemExit("Set GEMINI_API_KEY first (free key: aistudio.google.com, 'Get API key').")
print(f"server: {BASE_URL}  model: {MODEL}  key: {KEY[:4]}...")
