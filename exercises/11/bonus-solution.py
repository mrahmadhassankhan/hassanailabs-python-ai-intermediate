# Bonus exercise 11: retry only what deserves it (one solution)
import time

from solution import AuthError, RateLimitError, ServerError


def ask_with_retries(call, tries=3):
    for attempt in range(1, tries + 1):
        try:
            return call()
        except AuthError:
            raise                                   # a bad key: retrying cannot help
        except (RateLimitError, ServerError) as e:
            if attempt == tries:
                e.add_note(f"gave up after {tries} tries")
                raise
            if isinstance(e, RateLimitError):
                time.sleep(e.retry_after)


failures = [RateLimitError("busy", retry_after=0.01), RateLimitError("busy", retry_after=0.01)]


def flaky():
    if failures:
        raise failures.pop(0)
    return "ok"


def down():
    raise ServerError("down", 503)


print(ask_with_retries(flaky))
try:
    ask_with_retries(down, tries=2)
except ServerError as e:
    print(e, e.__notes__)
