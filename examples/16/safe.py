import os
import pprint
import shutil
import tempfile
import textwrap
from pathlib import Path


def save_safely(path, text):
    """Write to a temp file in the same folder, then swap it in. A crash never leaves half a file."""
    fd, tmp = tempfile.mkstemp(dir=Path(path).parent, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)                                        # one step: the old file or the new one


save_safely("settings.json", '{"model": "practice"}')
Path("out").mkdir(exist_ok=True)
shutil.copy("settings.json", "settings.backup.json")            # copy a file
shutil.move("settings.backup.json", "out/settings.backup.json")  # move (or rename) it
print(sorted(p.name for p in Path("out").iterdir()))
shutil.rmtree("out")                                            # delete a folder and everything in it
Path("settings.json").unlink()

with tempfile.TemporaryDirectory() as tmp:                      # a folder that deletes itself
    print(Path(tmp).exists(), end=" ")
print(Path(tmp).exists())

config = {"model": "gemini-2.5-flash", "safety": {"harassment": "block", "hate": "block"}, "tools": ["clock", "search"]}
pprint.pprint(config, width=50)                                 # readable nested data
print(textwrap.fill("A long answer from the model, wrapped to a fixed width so it reads well in a terminal.", 40))
