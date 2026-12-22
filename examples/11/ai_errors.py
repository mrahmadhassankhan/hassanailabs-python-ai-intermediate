class AIError(Exception):
    """Base class: catch this to catch every AI problem."""

    def __init__(self, message, status):
        super().__init__(message)
        self.status = status


class BadRequest(AIError): pass
class AuthError(AIError): pass
class ServerError(AIError): pass


class RateLimitError(AIError):
    def __init__(self, message, retry_after=1.0):
        super().__init__(message, 429)
        self.retry_after = retry_after


def from_response(status, body):
    message = body.get("error", {}).get("message", "unknown error")
    if status == 429:
        return RateLimitError(message, retry_after=2.0)
    if status in (401, 403):
        return AuthError(message, status)
    if status >= 500:
        return ServerError(message, status)
    return BadRequest(message, status)


for status, body in [(429, {"error": {"message": "Resource exhausted"}}),
                     (403, {"error": {"message": "API key not valid"}}), (503, {})]:
    try:
        raise from_response(status, body)
    except RateLimitError as e:
        print(f"{e.status}: wait {e.retry_after} s and retry ({e})")
    except AuthError as e:
        print(f"{e.status}: fix your key, retrying will not help ({e})")
    except AIError as e:
        print(f"{e.status}: {type(e).__name__}, try another model ({e})")
