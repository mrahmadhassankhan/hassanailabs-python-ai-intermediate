from notes_ai.search import search


def test_search_finds_word():
    assert search(["Buy milk", "Call Ali"], "milk") == ["Buy milk"]
