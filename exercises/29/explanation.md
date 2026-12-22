# Exercise 29 explained

- **A function as the `type`.** argparse calls `temperature("0.3")` for you. A `ValueError` inside it becomes
  `invalid temperature value: 'hot'`, and an `ArgumentTypeError` becomes your own message. Either way argparse prints
  the usage line, the error, and stops with exit status 2.
- **`nargs`.** `"*"` lets the text be zero or more words, so it can come from a pipe instead. `"+"` on `--labels` needs
  at least one label.
- **stdout for answers, stderr for problems.** `label My card was charged twice > out.txt` saves only the label.
  Errors still show on the screen.
- **Exit statuses.** 0 means it worked, 1 means the call failed, and 2 means the command line was wrong (the same number
  argparse uses). Scripts and other programs read the status, not the words.
- **`main(argv, stdin, stdout)`.** Taking these as parameters lets a test call your command with no terminal at all.
  That is how `check.py` tests it.
