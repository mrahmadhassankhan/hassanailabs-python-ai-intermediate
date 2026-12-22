import sys

from promptkit import PROMPTS, __version__, render


def main():
    args = sys.argv[1:]
    if not args or args[0] == "list":
        print(f"promptkit {__version__}: {', '.join(PROMPTS)}")
    elif args[0] == "show":
        print(render(args[1], n=3, labels="a, b", language="Urdu", text="<your text>"))
    else:
        print("usage: promptkit [list | show NAME]")
        return 2
    return 0
