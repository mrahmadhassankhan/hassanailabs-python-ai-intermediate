"""Bonus 34 (solution): tools that need the person's yes."""
import inspect

TOOLS, CONFIRM = {}, set()


def tool(fn=None, *, confirm=False):
    def register(f):
        TOOLS[f.__name__] = f
        if confirm:
            CONFIRM.add(f.__name__)
        return f
    return register(fn) if fn else register


@tool
def word_count(text: str) -> int:
    """Count the words in a text."""
    return len(text.split())


@tool(confirm=True)
def send_reply(to: str, text: str) -> str:
    """Send a reply to a customer."""
    return f"sent to {to}"


def run_tool(call, ask=input):
    fn = TOOLS.get(call["name"])
    if fn is None or set(call.get("args", {})) != set(inspect.signature(fn).parameters):
        return {"error": "not an allowed call"}
    if call["name"] in CONFIRM:
        if ask(f"{call['name']} {call['args']}? (yes/no) ").strip().lower() != "yes":
            return {"error": "the person said no"}
    return {"result": fn(**call["args"])}


if __name__ == "__main__":
    reply = {"name": "send_reply", "args": {"to": "sara", "text": "Your refund is on its way."}}
    print(run_tool(reply, ask=lambda q: "no"))
    print(run_tool(reply, ask=lambda q: "yes"))
    print(run_tool({"name": "word_count", "args": {"text": "no question asked"}}))
