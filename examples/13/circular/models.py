from circular.tools import TOOLS                    # models needs tools ...

DEFAULT_MODEL = "practice"


def describe():
    return f"{DEFAULT_MODEL} with {len(TOOLS)} tools"
