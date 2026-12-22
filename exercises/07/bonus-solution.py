# Bonus exercise 7: a cache decorator with a counter (one solution)
from functools import wraps


def cache_replies(fn):
    replies = {}

    @wraps(fn)
    def wrapper(prompt):
        if prompt in replies:
            wrapper.hits += 1
        else:
            wrapper.misses += 1
            replies[prompt] = fn(prompt)
        return replies[prompt]
    wrapper.hits = wrapper.misses = 0
    return wrapper


def log_calls(fn):
    @wraps(fn)
    def wrapper(*args):
        print("model called with", args)
        return fn(*args)
    return wrapper


@cache_replies              # outside: checked first, so cached prompts never reach the log
@log_calls                  # inside: only real model calls are logged
def ask(prompt):
    return f"(practice answer) {prompt}"


for p in ["hi", "what is a closure?", "hi", "hi"]:
    ask(p)
print("hits:", ask.hits, "misses:", ask.misses)
