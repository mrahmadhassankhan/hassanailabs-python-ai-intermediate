DEFAULT_MODEL = "practice"


def describe():
    from fixed.tools import TOOLS                   # fix 1: import inside the function, when it runs
    return f"{DEFAULT_MODEL} with {len(TOOLS)} tools"
