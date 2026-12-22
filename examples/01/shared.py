class Bot:
    history = []                   # BUG: one list for every Bot

    def __init__(self, name):
        self.name = name

    def remember(self, text):
        self.history.append(text)


class FixedBot:
    def __init__(self, name):
        self.name = name
        self.history = []          # each object gets its own new list

    def remember(self, text):
        self.history.append(text)


a, b = Bot("Ava"), Bot("Max")
a.remember("My name is Sara")
print("Max remembers:", b.history)
c, d = FixedBot("Ava"), FixedBot("Max")
c.remember("My name is Sara")
print("Fixed Max remembers:", d.history)
