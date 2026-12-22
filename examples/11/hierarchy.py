print([c.__name__ for c in KeyboardInterrupt.__mro__])   # not an Exception: Ctrl+C still works
print([c.__name__ for c in ValueError.__mro__])
print(issubclass(KeyError, LookupError), issubclass(TimeoutError, OSError))


def summarise(text):
    try:
        return text.uper()                     # a typo: AttributeError
    except Exception:
        pass                                   # BAD: the bug disappears silently


print("summary:", summarise("Errors should never pass silently."))
