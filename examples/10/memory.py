import heapq
from collections import deque
from functools import lru_cache


class ChatWindow:
    """Keeps only the last few messages: the part of the history a model sees."""

    def __init__(self, size):
        self.messages = deque(maxlen=size)

    def add(self, role, text):
        self.messages.append((role, text))


@lru_cache(maxsize=1024)
def reply(prompt):                                 # the same prompt is answered once
    return f"(practice) answer to {prompt!r}"


def top_notes(scores, k=2):                        # the best k notes for retrieval
    return heapq.nlargest(k, scores, key=scores.get)


window = ChatWindow(size=3)
for text in ["hi", "my name is Sara", "what is RAG?", "and embeddings?"]:
    window.add("user", text)
    window.add("model", reply(text))
print(list(window.messages)[0], "...", len(window.messages), "messages kept")
print(reply("hi"), reply.cache_info().hits, "cache hit")
print(top_notes({"rag.md": 0.81, "python.md": 0.22, "vectors.md": 0.77}))
