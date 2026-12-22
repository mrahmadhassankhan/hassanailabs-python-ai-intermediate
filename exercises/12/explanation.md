# Exercise 12 explained

A logger is named (`getLogger(name)`), has a level, and sends its records to handlers; each handler decides where the
lines go and, with its formatter, how they look. `getLogger` returns the SAME object every time for the same name, so
calling `addHandler` again would write every line twice: that is why the setup checks `logger.handlers` first.

`%s` arguments are filled in only when the line is actually written, so a hidden DEBUG line costs almost nothing. An
f-string would build the text every time, even when it is thrown away.

A filter sees every record before it is written. `record.getMessage()` merges `msg` and `args`, so the secret is found
even when it arrives as an argument; replacing it there keeps API keys out of log files, which are often shared with
colleagues or support tools.

`logger.exception` logs at ERROR level and adds the traceback. Use it only inside `except`, where there is a traceback
to add.

Another way: `logging.basicConfig(filename=path, ...)` configures the root logger in one line, which is fine for small
scripts; named loggers are better in a package, because each module can be tuned on its own.
