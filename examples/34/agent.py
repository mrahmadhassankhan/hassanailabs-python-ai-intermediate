"""Project 3: an agent loop. The model asks for tools, the code checks and runs them, until there is an answer."""
import json
import logging
import os

import httpx

from tools import TOOLS, TYPES, declaration

log = logging.getLogger("agent")


def gemini(contents, declarations):
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    body = {"contents": contents, "tools": [{"functionDeclarations": declarations}]}
    r = httpx.post(f"{base}/v1beta/models/gemini-2.5-flash:generateContent", json=body,
                   headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY", "")}, timeout=60)
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]


def check(call):
    fn = TOOLS.get(call["name"])
    if fn is None:
        return f"{call['name']} is not an allowed tool"
    expected = declaration(fn)["parameters"]["properties"]
    args = call.get("args", {})
    if set(args) != set(expected):
        return f"{call['name']} takes {sorted(expected)}, not {sorted(args)}"
    for name, value in args.items():
        wanted = [t for t, n in TYPES.items() if n == expected[name]["type"]][0]
        if wanted is float and isinstance(value, int):
            continue
        if not isinstance(value, wanted):
            return f"{name} should be {wanted.__name__}"
    return None


def run_tool(call):
    problem = check(call)
    if problem:
        return {"error": problem}
    try:
        return {"result": TOOLS[call["name"]](**call["args"])}
    except (ValueError, TypeError) as e:
        return {"error": str(e)}


def run_agent(model, question, max_steps=5):
    contents = [{"role": "user", "parts": [{"text": question}]}]
    declarations = [declaration(fn) for fn in TOOLS.values()]
    for step in range(1, max_steps + 1):
        part = model(contents, declarations)
        if "functionCall" not in part:
            return part["text"]
        call = part["functionCall"]
        response = run_tool(call)
        log.info("step %d: %s(%s) -> %s", step, call["name"], json.dumps(call.get("args", {})), json.dumps(response))
        contents.append({"role": "model", "parts": [{"functionCall": call}]})
        contents.append({"role": "user", "parts": [{"functionResponse": {"name": call["name"], "response": response}}]})
    return f"stopped after {max_steps} steps without an answer"


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    for q in ["What is the weather in Lahore?", "Add 2.5 and 4", "Search the notes about refunds"]:
        print(run_agent(gemini, q))
