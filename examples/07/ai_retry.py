import time
from functools import wraps


def retry(times=3, wait=0.1):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except ConnectionError as e:
                    if attempt == times:
                        raise                          # out of tries: let the error through
                    print(f"  attempt {attempt} failed ({e}), waiting {wait * attempt:.1f} s")
                    time.sleep(wait * attempt)
        return wrapper
    return decorator


def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print(f"calling {fn.__name__}{args}")
        return fn(*args, **kwargs)
    return wrapper


busy = 2                                               # a fake server that is busy twice


@log_call
@retry(times=4, wait=0.1)
def call_model(prompt):
    global busy
    if busy:
        busy -= 1
        raise ConnectionError("429 too many requests")
    return f"(model) answer to {prompt}"


print(call_model("What is a decorator?"))
