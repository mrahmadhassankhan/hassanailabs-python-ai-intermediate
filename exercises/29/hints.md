# Exercise 29 hints

1. `temperature`: `value = float(text)` (argparse turns a ValueError into "invalid temperature value"), then
   `if not 0 <= value <= 2: raise argparse.ArgumentTypeError(f"{value} is not between 0 and 2")`, then `return value`.
2. `build_parser`: `parser = argparse.ArgumentParser(prog="label")`, then one `add_argument` per option. Pass the function
   itself as the type: `type=temperature`, with no brackets. Return the parser.
3. `read_text`: `" ".join(words).strip() or stdin.read().strip()`. `build_prompt`: one f-string with `", ".join(labels)`.
4. `main`: `args = build_parser().parse_args(argv)`. Use `print(..., file=sys.stderr)` for problems and
   `print(..., file=stdout)` for the answer, so a pipe gets only the answer. Wrap the `httpx.post` and
   `raise_for_status()` in `try` / `except httpx.HTTPError`.
