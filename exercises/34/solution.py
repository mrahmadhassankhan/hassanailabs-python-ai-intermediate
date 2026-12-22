"""Exercise 34 (solution): a small agent with two tools."""
import inspect

TOOLS = {}
TYPES = {str: "STRING", int: "INTEGER", float: "NUMBER", bool: "BOOLEAN"}


def tool(fn):
    TOOLS[fn.__name__] = fn
    return fn


def declaration(fn):
    params = inspect.signature(fn).parameters
    return {"name": fn.__name__, "description": inspect.getdoc(fn).splitlines()[0],
            "parameters": {"type": "OBJECT", "properties": {n: {"type": TYPES[p.annotation]} for n, p in params.items()},
                           "required": [n for n, p in params.items() if p.default is inspect.Parameter.empty]}}


@tool
def word_count(text: str) -> int:
    """Count the words in a text."""
    return len(text.split())


@tool
def convert(amount: float, rate: float) -> float:
    """Convert an amount of money with an exchange rate."""
    if rate <= 0:
        raise ValueError("the rate must be positive")
    return round(amount * rate, 2)


def check_call(call):
    fn = TOOLS.get(call.get("name"))
    if fn is None:
        return f"{call.get('name')} is not an allowed tool"
    params = inspect.signature(fn).parameters
    args = call.get("args", {})
    if set(args) != set(params):
        return f"{fn.__name__} takes {sorted(params)}"
    for name, value in args.items():
        wanted = params[name].annotation
        if not (isinstance(value, wanted) or (wanted is float and isinstance(value, int))):
            return f"{name} should be {wanted.__name__}"
    return None


def run_tool(call):
    problem = check_call(call)
    if problem:
        return {"error": problem}
    try:
        return {"result": TOOLS[call["name"]](**call["args"])}
    except ValueError as e:
        return {"error": str(e)}


def run_agent(model, question, max_steps=4):
    contents = [{"role": "user", "parts": [{"text": question}]}]
    declarations = [declaration(fn) for fn in TOOLS.values()]
    for _ in range(max_steps):
        part = model(contents, declarations)
        if "functionCall" not in part:
            return part["text"]
        call = part["functionCall"]
        contents.append({"role": "model", "parts": [{"functionCall": call}]})
        contents.append({"role": "user", "parts": [{"functionResponse": {"name": call["name"], "response": run_tool(call)}}]})
    return "stopped: too many steps"
