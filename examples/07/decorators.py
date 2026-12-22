import time
from functools import wraps


def timed(fn):
    @wraps(fn)                                   # copy fn's name and docstring onto the wrapper
    def wrapper(*args, **kwargs):                # accept any arguments...
        start = time.perf_counter()
        result = fn(*args, **kwargs)             # ...and pass them all on
        print(f"{fn.__name__} took {time.perf_counter() - start:.2f} s")
        return result
    return wrapper


@timed                                           # the same as: ask = timed(ask)
def ask(prompt, delay=0.1):
    """Pretend to call a model."""
    time.sleep(delay)
    return f"answer to {prompt!r}"


print(ask("hi", delay=0.2))
print(ask.__name__, "|", ask.__doc__)
