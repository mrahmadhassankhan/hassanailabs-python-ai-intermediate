replies = ["ok", "fine", "Here is a detailed answer"]

for r in replies:
    if len(r) > 20:
        print("long reply found:", r)
        break
else:                                   # runs only when the loop ended with NO break
    print("no long reply")

for r in replies[:2]:
    if len(r) > 20:
        break
else:
    print("no long reply in the first two")

try:
    value = int("42")
except ValueError:
    print("not a number")
else:                                   # runs only when try raised nothing
    print("parsed", value)
