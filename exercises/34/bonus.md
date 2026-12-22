# Bonus exercise 34: a tool that needs a yes

Add a tool `send_reply(to: str, text: str)` that needs the person's permission. Give `@tool` an option,
`@tool(confirm=True)`, and make `run_tool` ask "Send a reply to ...? (yes/no)" before running such a tool. A "no"
becomes `{"error": "the person said no"}`, which the model can read. Test it with a scripted model and a fake `ask`.

A solution is in `bonus-solution.py`.
