class Conversation:
    """A chat history that behaves like a built-in list."""

    def __init__(self, messages=None):
        self.messages = list(messages or [])      # (role, text) tuples

    def __len__(self):                            # len(chat)
        return len(self.messages)

    def __getitem__(self, index):                 # chat[0], chat[-2:]
        if isinstance(index, slice):              # chat[-2:] passes slice(-2, None, None)
            return Conversation(self.messages[index])
        return self.messages[index]

    def __setitem__(self, index, message):        # chat[0] = ("user", "hi")
        self.messages[index] = message

    def __delitem__(self, index):                 # del chat[0]
        del self.messages[index]

    def __contains__(self, text):                 # "refund" in chat
        return any(text in t for _, t in self.messages)

    def __iter__(self):                           # for role, text in chat
        return iter(self.messages)

    def __add__(self, other):                     # chat + other_chat
        return Conversation(self.messages + other.messages)

    def __iadd__(self, message):                  # chat += ("user", "hi")
        self.messages.append(message)
        return self

    def __repr__(self):
        return f"Conversation({len(self)} messages)"

    @property
    def tokens(self):                             # about 4 characters per token
        return sum(len(t) for _, t in self.messages) // 4 + 1


chat = Conversation([("user", "Hi, I want a refund"), ("model", "Sorry to hear that!")])
chat += ("user", "My order 1042 arrived broken")
print(len(chat), chat[0], chat[-2:])
print("refund" in chat, "pizza" in chat, chat.tokens)
recent = chat[-2:] + Conversation([("model", "I will help.")])
for role, text in recent:
    print(f"{role:>5}: {text}")
