"""Tools: plain Python functions that the model may ask to call. @tool registers them."""
import inspect

TOOLS = {}
TYPES = {str: "STRING", int: "INTEGER", float: "NUMBER", bool: "BOOLEAN"}


def tool(fn):
    TOOLS[fn.__name__] = fn                                # the registry is also the allow-list
    return fn


def declaration(fn):
    params = inspect.signature(fn).parameters
    return {"name": fn.__name__,
            "description": inspect.getdoc(fn).splitlines()[0],
            "parameters": {"type": "OBJECT",
                           "properties": {n: {"type": TYPES[p.annotation]} for n, p in params.items()},
                           "required": [n for n, p in params.items() if p.default is inspect.Parameter.empty]}}


WEATHER = {"lahore": 18, "karachi": 26, "islamabad": 12}
NOTES = {"refunds": "Refunds take 5 working days.", "delivery": "Delivery is free above 5000 rupees."}


@tool
def get_weather(city: str) -> dict:
    """Get today's temperature in a city, in degrees Celsius."""
    if city.lower() not in WEATHER:
        raise ValueError(f"no weather for {city}")
    return {"city": city, "celsius": WEATHER[city.lower()]}


@tool
def add(a: float, b: float) -> float:
    """Add two numbers exactly, instead of guessing."""
    return a + b


@tool
def search_notes(query: str) -> str:
    """Search the shop's notes about refunds and delivery."""
    return next((text for key, text in NOTES.items() if key[:5] in query.lower()), "nothing found")


if __name__ == "__main__":
    import json
    print(json.dumps(declaration(get_weather)))
