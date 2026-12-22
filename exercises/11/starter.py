# Exercise 11: a family of AI errors
# Replace each "raise NotImplementedError" and fill in the classes. Run: python check.py
import json


class AIError(Exception):
    """__init__(self, message, status): pass message to Exception (super) and store self.status."""
    pass


class AuthError(AIError):
    pass


class ServerError(AIError):
    pass


class RateLimitError(AIError):
    """__init__(self, message, retry_after=1.0): status is always 429; store self.retry_after."""
    pass


def error_from(status, message):
    """Return (do not raise) the right error object: 429 -> RateLimitError, 401 or 403 -> AuthError,
    500 or more -> ServerError, anything else -> AIError."""
    raise NotImplementedError


def parse_reply(text):
    """Return json.loads(text). If it is not JSON, raise AIError("reply was not JSON", 200)
    FROM the JSONDecodeError, so the cause is kept."""
    raise NotImplementedError


def status_of(reply):
    """EAFP: return reply["error"]["code"]; if the keys are missing (KeyError) or reply is not a dict (TypeError),
    return 200."""
    raise NotImplementedError


def call_all(calls):
    """calls is a list of functions with no arguments. Call each one. Collect every AIError they raise and keep
    going. If any failed, raise ExceptionGroup("some calls failed", errors); otherwise return the list of results."""
    raise NotImplementedError
