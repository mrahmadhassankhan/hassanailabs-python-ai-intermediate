# Exercise 13 explained

`importlib.import_module` imports a module whose name you only know while the program runs, for example from a
settings file. That is how plug-in systems work: each provider is a module with the same shape (a `Provider` class),
so adding a new model means adding one file, and no `if name == ...` chain grows in the main code.

Python imports each module once and keeps it in `sys.modules`; later imports return that same object. So
`is_loaded` only has to look in that dict.

`__all__` is a module's own list of public names: `from module import *` uses it, and so do documentation tools. Without
it, the convention is that a leading underscore means "private".

`read_env` splits at the first `=` only (`split("=", 1)`), because a value may contain `=` itself. In real projects
`python-dotenv` does this (and handles quotes and `export`); writing it once shows there is no magic.

Another way for `settings`: a dataclass with default values, filled with `Settings(**...)`. A plain dict keeps this
exercise short.
