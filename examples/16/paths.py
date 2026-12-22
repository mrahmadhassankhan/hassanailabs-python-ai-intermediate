import os
from pathlib import Path

p = Path("notes") / "week1" / "ai.md"             # / joins parts, on every operating system
print(p, "|", p.name, "|", p.stem, "|", p.suffix, "|", p.parent)
print(p.exists(), p.is_file(), p.parent.is_dir())
print(Path.cwd().name, "|", Path.home())           # where you ran the script, and your home folder
print(Path(__file__).resolve().parent.name)        # the folder of THIS file, wherever you run it from

print(sorted(x.name for x in Path("notes").iterdir()))       # one level
print(sorted(str(x) for x in Path("notes").glob("*.txt")))   # a pattern in one folder
print(sorted(str(x) for x in Path("notes").rglob("*.md")))   # every subfolder too

for folder, dirs, files in sorted(os.walk("notes")):          # the older way: folder by folder
    print(folder, sorted(files))

out = Path("out/reports/2026")
out.mkdir(parents=True, exist_ok=True)              # make missing parents, no error if it exists
print(out.is_dir())
