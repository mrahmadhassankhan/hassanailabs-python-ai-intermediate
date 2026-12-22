# Bonus 19: test the client with httpx.MockTransport. Run: pytest -q bonus-solution.py
import json

import httpx
import pytest

from solution import generate, safe_generate


def client_with(handler):
    return httpx.Client(base_url="http://test/v1beta", headers={"x-goog-api-key": "k"},
                        transport=httpx.MockTransport(handler))


def test_sends_key_and_url():
    seen = {}

    def handler(request):
        seen["url"], seen["key"] = str(request.url), request.headers["x-goog-api-key"]
        text = json.loads(request.content)["contents"][0]["parts"][0]["text"]
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": text.upper()}]}}]})

    assert generate(client_with(handler), "hi") == "HI"
    assert seen == {"url": "http://test/v1beta/models/practice:generateContent", "key": "k"}


def test_server_error():
    client = client_with(lambda request: httpx.Response(500, json={}))
    with pytest.raises(httpx.HTTPStatusError):
        generate(client, "hi")
    assert safe_generate(client, "hi") == "error 500"
