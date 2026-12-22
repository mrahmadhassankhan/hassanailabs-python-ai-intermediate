import httpx
from fastapi.testclient import TestClient

from chat_api import app, get_client


async def fake_client():
    def model(request):                                  # answers like Gemini, with no network
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": "Hi!"}]}}],
                                         "usageMetadata": {"totalTokenCount": 7}})
    async with httpx.AsyncClient(transport=httpx.MockTransport(model), base_url="http://model") as client:
        yield client

app.dependency_overrides[get_client] = fake_client
client = TestClient(app)


def test_chat():
    r = client.post("/chat", json={"message": "Hello"})
    assert r.status_code == 200
    assert r.json() == {"answer": "Hi!", "model": "gemini-2.5-flash", "tokens": 7}


def test_empty_message_is_422():
    assert client.post("/chat", json={"message": ""}).status_code == 422


def test_unknown_model_is_422():
    assert client.post("/chat", json={"message": "Hi", "model": "gpt-5"}).status_code == 422
