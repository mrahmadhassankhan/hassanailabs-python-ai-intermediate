def count_words(text):
    return len(text.split(" "))


def test_count_words():
    assert count_words("hello  world") == 2
