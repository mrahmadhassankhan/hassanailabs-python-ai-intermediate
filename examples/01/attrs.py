class Bot:
    kind = "chatbot"               # class attribute: one value, shared by every Bot

    def __init__(self, name):
        self.name = name           # instance attribute: each Bot has its own


a = Bot("Ava")
b = Bot("Max")
print(a.kind, b.kind)              # both read the class attribute
a.kind = "tutor"                   # this creates a NEW attribute on a only
print(a.kind, b.kind, Bot.kind)
print(a.__dict__)                  # the attributes stored on the object
print(b.__dict__)
print(vars(a) is a.__dict__)       # vars() gives you the same dictionary
