# Bonus 18: one readable pattern for a whole log line, with re.VERBOSE, MULTILINE and finditer.
import re
from collections import defaultdict

LINE = re.compile(r"""
    ^(?P<date>\d{4}-\d\d-\d\d) \s (?P<time>\d\d:\d\d:\d\d) \s
    (?P<level>[A-Z]+) \s
    model=(?P<model>[\w.-]+) \s
    tokens=(?P<tokens>\d+) \s
    ms=(?P<ms>\d+) \s
    status=(?P<status>\d{3})$
""", re.VERBOSE | re.MULTILINE)

LOG = """2026-12-21 14:05:09 INFO model=gemini-2.5-flash tokens=812 ms=930 status=200
2026-12-21 14:05:12 INFO model=gemini-2.5-pro tokens=1500 ms=2400 status=200
2026-12-21 14:06:01 WARNING model=gemini-2.5-flash tokens=0 ms=120 status=429
2026-12-21 14:06:30 INFO model=gemini-2.5-flash tokens=640 ms=870 status=200"""

times = defaultdict(list)
for m in LINE.finditer(LOG):
    times[m["model"]].append(int(m["ms"]))
    if m["status"] != "200":
        print("problem:", m["time"], m["model"], m["status"])
for model, ms in times.items():
    print(f"{model}: {sum(ms) / len(ms):.0f} ms on average over {len(ms)} calls")
