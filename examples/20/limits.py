import time

import httpx

from settings import BASE_URL, KEY, MODEL

client = httpx.Client(base_url=f"{BASE_URL}/v1beta", headers={"x-goog-api-key": KEY}, timeout=60)
prompt = {"contents": [{"parts": [{"text": "Explain rate limits [practice:busy-2]"}]}]}

tokens = client.post(f"/models/{MODEL}:countTokens", json=prompt).json()["totalTokens"]     # size first: free, and no quota used
print("prompt tokens:", tokens)

for attempt in range(1, 5):
    r = client.post(f"/models/{MODEL}:generateContent", json=prompt)
    if r.status_code == 429:                                 # rate limit: too many requests for now
        wait = 0.2 * 2 ** attempt                            # wait longer each time (real apps wait seconds)
        print(f"attempt {attempt}: 429 {r.json()['error']['status']}, waiting {wait:.1f} s")
        time.sleep(wait)
        continue
    r.raise_for_status()
    print(f"attempt {attempt}:", r.json()["candidates"][0]["content"]["parts"][0]["text"])
    break
