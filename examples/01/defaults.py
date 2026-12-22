def add_message(text, history=[]):       # BUG: the default list is made ONCE
    history.append(text)
    return history


print(add_message("hi"))
print(add_message("hello"))              # the same list again!


def add_message_fixed(text, history=None):
    if history is None:
        history = []                     # a new list on every call
    history.append(text)
    return history


print(add_message_fixed("hi"))
print(add_message_fixed("hello"))
