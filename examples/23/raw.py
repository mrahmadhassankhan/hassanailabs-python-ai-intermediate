import httpx

URL = "http://localhost:8765/v1beta/models/practice:streamGenerateContent?alt=sse"   # alt=sse: server-sent events
body = {"contents": [{"parts": [{"text": "What is streaming?"}]}]}

with httpx.stream("POST", URL, json=body, headers={"x-goog-api-key": "k"}, timeout=30) as r:
    for i, line in enumerate(r.iter_lines()):           # the body, one line at a time, as it arrives
        if i < 4:
            print(repr(line[:70]))
