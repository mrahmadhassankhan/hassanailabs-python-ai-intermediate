from functools import wraps


def repeat(times):                               # a decorator FACTORY: it returns a decorator
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return [fn(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator


def bold(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        return f"**{fn(*args, **kwargs)}**"
    return wrapper


@repeat(times=2)                                 # applied second (outside)
@bold                                            # applied first (closest to the function)
def greet(name):
    return f"hi {name}"


TOOLS = {}


def register(fn):                                # a registration decorator: returns fn unchanged
    TOOLS[fn.__name__] = fn
    return fn


@register
def get_time():
    return "12:00"


def describe(cls):                               # a class decorator: receives the class
    cls.describe = lambda self: f"{cls.__name__} with {vars(self)}"
    return cls


@describe
class Settings:
    def __init__(self):
        self.temperature = 0.7


print(greet("Sara"))
print(list(TOOLS), TOOLS["get_time"]())
print(Settings().describe())
