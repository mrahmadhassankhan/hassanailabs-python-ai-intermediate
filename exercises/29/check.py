# Checks exercise 29. Run: python check.py   (checks starter.py; starts the practice server by itself)
import contextlib, io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
os.environ["AI_BASE_URL"] = practice_server()
os.environ["GEMINI_API_KEY"] = "practice-key"


def parse_error(argv):
    """Parse argv and expect argparse to stop with exit status 2. Returns what it wrote to stderr."""
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            c.load().build_parser().parse_args(argv)
    except SystemExit as e:
        same(e.code, 2, f"the exit status for {argv}")
        return err.getvalue()
    raise AssertionError(f"parse_args({argv}) should stop with an error, but it did not")


def call(argv, stdin=""):
    out = io.StringIO()
    with contextlib.redirect_stderr(io.StringIO()):
        code = c.load().main(argv, io.StringIO(stdin), out)
    return code, out.getvalue()


@c.test("temperature accepts 0 to 2 and refuses the rest")
def _():
    m = c.load()
    same(m.temperature("0.3"), 0.3, 'temperature("0.3")')
    for bad in ["2.5", "-1"]:
        try:
            m.temperature(bad)
        except Exception as e:
            same(type(e).__name__, "ArgumentTypeError", f'the error for temperature("{bad}")')
        else:
            raise AssertionError(f'temperature("{bad}") should raise argparse.ArgumentTypeError')


@c.test("build_parser reads the text, the options and the flag")
def _():
    a = c.load().build_parser().parse_args(["my", "card", "-l", "billing", "other", "-t", "0.5", "--json"])
    same((a.text, a.labels, a.model, a.temperature, a.json),
         (["my", "card"], ["billing", "other"], "gemini-2.5-flash", 0.5, True), "(text, labels, model, temperature, json)")
    a = c.load().build_parser().parse_args([])
    same((a.text, a.labels, a.temperature, a.json), ([], ["billing", "shipping", "account"], 0.0, False), "the defaults")
    same("invalid choice" in parse_error(["hi", "-m", "gpt-5"]), True, "'invalid choice' in the error for -m gpt-5")
    same("not between 0 and 2" in parse_error(["hi", "-t", "9"]), True, "'not between 0 and 2' in the error for -t 9")


@c.test("read_text joins the words, or reads stdin when there are none")
def _():
    m = c.load()
    same(m.read_text(["my", "parcel"], io.StringIO("ignored")), "my parcel", "read_text with words")
    same(m.read_text([], io.StringIO("  from a pipe\n")), "from a pipe", "read_text with no words")


@c.test("build_prompt lists the labels and the message")
def _():
    same(c.load().build_prompt("hi", ["a", "b"]), "Labels: a, b\nMessage: hi\nAnswer with one label.", "build_prompt")


@c.test("main prints the label and returns the right exit status")
def _():
    same(call(["Where", "is", "my", "parcel?"]), (0, "shipping\n"), "main([...parcel...])")
    code, out = call(["--json", "-l", "billing", "account"], stdin="I forgot my password")
    same((code, json.loads(out)), (0, {"text": "I forgot my password", "label": "account"}), "main with --json and stdin")
    same(call([], stdin="")[0], 2, "the exit status with no text at all")
    os.environ["GEMINI_API_KEY"] = ""
    try:
        same(call(["hi"])[0], 1, "the exit status when the call fails (no key: 401)")
    finally:
        os.environ["GEMINI_API_KEY"] = "practice-key"


c.done()
