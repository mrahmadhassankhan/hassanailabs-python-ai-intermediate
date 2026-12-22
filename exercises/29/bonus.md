# Bonus exercise 29: label a whole file

Add a subcommand layout to the label command with `add_subparsers`: `label one TEXT...` works like today, and
`label file tickets.txt` labels every non-empty line of a file and prints `label<TAB>line` for each, then a count per
label to stderr. Exit with status 1 if any call failed.

A solution is in `bonus-solution.py` (it reuses `temperature`, `build_prompt` and `MODELS` from `solution.py`).
