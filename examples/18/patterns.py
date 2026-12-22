import re

html = "<b>Hi</b> and <b>bye</b>"
print(re.findall(r"<b>.*</b>", html))                 # greedy: as much as possible
print(re.findall(r"<b>.*?</b>", html))                # lazy: as little as possible

prices = "flash $0.30, pro $1.25, total 1.55 USD"
print(re.findall(r"(?<=\$)\d+\.\d+", prices))          # lookbehind: a $ before, not part of the match
print(re.findall(r"\d+\.\d+(?= USD)", prices))         # lookahead: " USD" after

print(re.findall(r"\b(\w+) \1\b", "the the model is is ready"))   # \1: the same text again

reply = "Answer:\nline one\nline two"
print(re.findall(r"^line \w+$", reply, flags=re.MULTILINE))   # ^ and $ at every line
print(re.search(r"Answer:(.*)", reply, flags=re.DOTALL).group(1).split())   # . also matches newlines

PHONE = re.compile(r"""
    (?P<code>\+92|0)      # country code or a leading 0
    3\d{2}                # mobile network
    -?\d{7}               # the number, with an optional dash
""", re.VERBOSE)
print(PHONE.search("call 0300-1234567 today").group(0))

print(re.sub(r"\d", "#", "key AIza123 card 4111"))              # replace every match
print(re.sub(r"\$(\d+\.\d+)", lambda m: f"Rs {float(m.group(1)) * 280:.0f}", prices))   # with a function
user_text = "cost (in $)?"
print(re.escape(user_text), bool(re.search(re.escape(user_text), "the cost (in $)? is low")))
