# Bonus exercise 32: a guarded tool runner

Write `run_model_action(call)` for the lesson's summariser: it uses your `allowed_action` with an allow-list of
`summarise_text` only, logs every refused call with its name and arguments, and asks the person at the keyboard to type
`yes` before any action that sends something (add a `send_reply` tool to the allow-list for this). Test it with the
injected email from the lesson and with a normal email.

A solution is in `bonus-solution.py`.
