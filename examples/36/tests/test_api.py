from conftest import FakeModel

from notes_app import api


def ask(client, question, session="test"):
    return client.post("/ask", json={"session": session, "question": question})


def test_answer_with_sources(client):
    r = ask(client, "What does the temperature change?")
    assert r.status_code == 200
    assert r.json() == {"answer": "From your notes: [1]", "sources": ["ai.md"]}


def test_no_model_call_when_the_notes_do_not_help(client, model):
    assert ask(client, "What should I eat for dinner?").json()["answer"] == api.NO_ANSWER
    assert model.calls == 0


def test_bad_input_is_422(client):
    assert ask(client, "hi", session="../admin").status_code == 422
    assert ask(client, "x" * 1001).status_code == 422


def test_stream_and_history(client):
    r = client.post("/ask/stream", json={"session": "s1", "question": "What is an embedding?"})
    assert r.text == "From your notes: [1]"
    assert client.get("/history/s1").json() == [
        {"role": "user", "text": "What is an embedding?"},
        {"role": "assistant", "text": "From your notes: [1]"}]


def test_model_failure_is_502(client):
    api.app.dependency_overrides[api.get_model] = lambda: FakeModel(fail=True)
    r = ask(client, "Where does the key live?")
    assert (r.status_code, r.json()) == (502, {"detail": "the model failed"})
