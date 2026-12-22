import getpass
import os

key = os.getenv("GEMINI_API_KEY") or getpass.getpass("API key (not shown): ")
print(f"Got a key of {len(key)} characters, ending in ...{key[-4:]}")
