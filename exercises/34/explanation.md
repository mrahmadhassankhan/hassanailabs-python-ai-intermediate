# Exercise 34 explained

- **The registry is the allow-list.** `@tool` adds a function to `TOOLS`, and only functions in `TOOLS` can ever run.
  A model that asks for `send_money` gets an error back, not an action.
- **Declarations from signatures.** The model learns about each tool from its name, the first line of its docstring and
  its typed parameters. Writing them by hand would drift away from the real functions; `inspect.signature` keeps them
  in step.
- **Check, then run, then report.** `check_call` refuses wrong names, arguments and types. `run_tool` turns a
  ValueError into an error message, so a bad call never crashes the program, and the model can read what went wrong.
- **`max_steps`.** A model can ask for tools forever. A limit makes sure the loop always ends.
- **A scripted model** makes the loop testable: every step is predictable, with no network and no cost.
