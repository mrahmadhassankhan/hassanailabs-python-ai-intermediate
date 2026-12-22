"""Runs the check of every exercise and prints one line each.

python check_all.py               checks your starter.py files
python check_all.py solution.py   checks the solutions instead
"""
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
target = sys.argv[1] if len(sys.argv) > 1 else "starter.py"
folders = sorted(f for f in os.listdir(here) if f.isdigit() and len(f) == 2)
done = 0
for folder in folders:
    path = os.path.join(here, folder)
    if not os.path.exists(os.path.join(path, "check.py")):
        continue
    r = subprocess.run([sys.executable, "check.py", target], cwd=path, capture_output=True, text=True, timeout=120)
    lines = r.stdout.strip().splitlines()
    last = lines[-1] if lines else ""
    ok = r.returncode == 0
    done += ok
    print(f"{'DONE' if ok else 'TODO'}  exercise {folder}  {last}")
print(f"\n{done} of {len(folders)} exercises pass with {target}.")
sys.exit(0 if done == len(folders) else 1)
