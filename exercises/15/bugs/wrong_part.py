"""A client with a bug, used by check.py to see if your tests catch it."""
import os

URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def get_key():
    key = os.environ.get("GEMINI_API_KEY", "")
    if not key:
        raise RuntimeError("GEMINI_API_KEY is not set")
    return key


def ask(prompt, http, model="gemini-2.5-flash", tries=2):
    """Send the prompt with http.post and return the reply's text. A 5xx answer is tried again, up to `tries` times."""
    for attempt in range(tries):
        response = http.post(URL.format(model=model), headers={"x-goog-api-key": get_key()},
                             json={"contents": [{"parts": [{"text": prompt}]}]})
        if response.status_code >= 500 and attempt < tries - 1:
            continue
        response.raise_for_status()
        return response.json()["candidates"][0]["content"]["parts"][-1].get("txt", "")
