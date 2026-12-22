import httpx

BASE = "http://localhost:8765"                       # the practice server (python practice/practice_ai.py)

r = httpx.get(f"{BASE}/hello", params={"name": "Ahmad Khan"})     # params= builds ?name=Ahmad+Khan
print(r.status_code, r.url)
print(r.headers["content-type"])
print(r.json())

r = httpx.get(f"{BASE}/nothing-here")
print(r.status_code, r.json()["error"]["status"])

r = httpx.post(f"{BASE}/v1beta/models/practice:generateContent",
               headers={"x-goog-api-key": "any-text"},                 # headers=: extra information
               json={"contents": [{"parts": [{"text": "What is HTTP?"}]}]})   # json=: the body, as JSON
print(r.status_code, r.json()["candidates"][0]["content"]["parts"][0]["text"])
