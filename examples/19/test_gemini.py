import json

import httpx

from gemini import GeminiClient


def fake_gemini(request):
    """Answers like Gemini, inside the test: no server, no network."""
    body = json.loads(request.content)
    assert request.headers["x-goog-api-key"] == "test-key"
    text = body["contents"][0]["parts"][0]["text"]
    return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": f"echo: {text}"}]}}]})


def test_generate_with_mock_transport():
    ai = GeminiClient(key="test-key", base_url="http://test", transport=httpx.MockTransport(fake_gemini))
    assert ai.generate("hi") == "echo: hi"


def test_http_error_is_raised():
    ai = GeminiClient(key="test-key", base_url="http://test",
                      transport=httpx.MockTransport(lambda request: httpx.Response(429, json={})))
    try:
        ai.generate("hi")
    except httpx.HTTPStatusError as e:
        assert e.response.status_code == 429
    else:
        raise AssertionError("expected HTTPStatusError")
