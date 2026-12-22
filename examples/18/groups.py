import re

log = "2026-12-21 14:05 model=gemini-2.5-flash tokens=812 ms=930"

print(len("\n"), len(r"\n"))                     # r"...": the backslash stays a backslash
m = re.search(r"tokens=(\d+) ms=(\d+)", log)          # ( ) captures a group
print(m.group(0), "|", m.group(1), m.group(2))

m = re.search(r"model=(?P<model>[\w.-]+)", log)       # a named group
print(m.group("model"), m.groupdict())

m = re.search(r"(?:\d{4}-\d\d-\d\d) (\d\d:\d\d)", log)   # (?:...) groups without capturing
print(m.groups())

for m in re.finditer(r"(\w+)=(\d+)", log):            # every match, as match objects
    print(m.group(1), int(m.group(2)), m.span())
