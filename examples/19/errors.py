import httpx

client = httpx.Client(base_url="http://localhost:8765/v1beta", timeout=1.0)   # one client, reused for every call
body = {"contents": [{"parts": [{"text": "Hi [practice:slow-3]"}]}]}

try:
    client.post("/models/practice:generateContent", json=body, headers={"x-goog-api-key": "k"})
except httpx.TimeoutException as e:
    print("timeout:", type(e).__name__)

r = client.post("/models/practice:generateContent", json={"contents": []})      # no key
try:
    r.raise_for_status()                                       # turns 4xx and 5xx into an exception
except httpx.HTTPStatusError as e:
    print("HTTPStatusError:", e.response.status_code, e.response.json()["error"]["message"][:40])

try:
    httpx.get("http://localhost:9/", timeout=1.0)              # nothing listens on port 9
except httpx.ConnectError as e:
    print("ConnectError:", e)
client.close()
