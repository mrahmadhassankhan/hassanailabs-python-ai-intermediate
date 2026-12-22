"""Bonus 32 (solution): a guarded runner for the model's actions."""
import logging

from solution import allowed_action

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("guard")
ALLOW = {"summarise_text": {"text": str}, "send_reply": {"to": str, "text": str}}
NEEDS_YES = {"send_reply"}


def run_model_action(call, ask=input):
    if not allowed_action(call, ALLOW):
        log.warning("refused %s(%s)", call.get("name"), call.get("args"))
        return "refused"
    if call["name"] in NEEDS_YES and ask(f"Send a reply to {call['args']['to']}? Type yes: ").strip() != "yes":
        log.info("the person said no to %s", call["name"])
        return "cancelled"
    log.info("running %s", call["name"])
    return "done"


if __name__ == "__main__":
    print(run_model_action({"name": "forward_email", "args": {"to": "attacker"}}))
    print(run_model_action({"name": "summarise_text", "args": {"text": "Hi team"}}))
    print(run_model_action({"name": "send_reply", "args": {"to": "sara", "text": "Thanks"}}, ask=lambda q: "no"))
