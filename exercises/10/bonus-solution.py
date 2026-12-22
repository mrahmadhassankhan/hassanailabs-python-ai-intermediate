# Bonus exercise 10: a token-aware chat window (one solution)
from collections import deque


def tokens(text):
    return len(text) // 4 + 1


class TokenWindow:
    def __init__(self, max_tokens):
        self.max_tokens = max_tokens
        self.messages = deque()
        self.total = 0

    def add(self, text):
        self.messages.append(text)
        self.total += tokens(text)
        while self.total > self.max_tokens and len(self.messages) > 1:
            self.total -= tokens(self.messages.popleft())

    def __len__(self):
        return len(self.messages)


window = TokenWindow(20)
for text in ["hi", "my name is Sara", "please explain retrieval augmented generation", "thanks", "and embeddings?"]:
    window.add(text)
    print(f"{window.total:>2} tokens, {len(window)} messages: {list(window.messages)}")
