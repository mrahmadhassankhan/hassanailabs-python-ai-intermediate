# Exercise 11: a family of AI errors (solution)
# Run: python check.py solution.py
import json


class AIError(Exception):
    def __init__(self, message, status):
        super().__init__(message)
        self.status = status


class AuthError(AIError):
    pass


class ServerError(AIError):
    pass


class RateLimitError(AIError):
    def __init__(self, message, retry_after=1.0):
        super().__init__(message, 429)
        self.retry_after = retry_after


def error_from(status, message):
    if status == 429:
        return RateLimitError(message)
    if status in (401, 403):
        return AuthError(message, status)
    if status >= 500:
        return ServerError(message, status)
    return AIError(message, status)


def parse_reply(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise AIError("reply was not JSON", 200) from e


def status_of(reply):
    try:
        return reply["error"]["code"]
    except (KeyError, TypeError):
        return 200


def call_all(calls):
    results, errors = [], []
    for call in calls:
        try:
            results.append(call())
        except AIError as e:
            errors.append(e)
    if errors:
        raise ExceptionGroup("some calls failed", errors)
    return results
