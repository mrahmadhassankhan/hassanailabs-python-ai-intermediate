import importlib
from pathlib import Path

name = "aiapp.prompts"
mod = importlib.import_module(name)                 # import by a name held in a string
print(mod.build_prompt("hi").splitlines()[0])

path = Path("aiapp/prompts.py")
old = path.read_text()
path.write_text(old.replace("one sentence", "two sentences"))   # edit the file while the program runs
importlib.reload(mod)                               # run the file again, into the same module object
print(mod.build_prompt("hi").splitlines()[0])
path.write_text(old)                                # put the file back
