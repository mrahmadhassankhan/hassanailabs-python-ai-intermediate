import traceback
import warnings

reply = {"candidates": []}

if "candidates" in reply and reply["candidates"]:      # LBYL: look before you leap
    print(reply["candidates"][0])
else:
    print("LBYL: no candidates")

try:                                                    # EAFP: easier to ask forgiveness than permission
    print(reply["candidates"][0])
except IndexError:
    print("EAFP: no candidates")


def tokens_left(limit, used):
    assert used >= 0, "used can never be negative"     # a check for YOUR bugs (python -O removes it)
    return limit - used


print(tokens_left(1000, 250))
warnings.warn("temperature above 1.5 gives odd answers", UserWarning)   # a warning, not an error
try:
    tokens_left(1000, -5)
except AssertionError:
    print(traceback.format_exc().splitlines()[-1])     # the traceback as text, for a log
