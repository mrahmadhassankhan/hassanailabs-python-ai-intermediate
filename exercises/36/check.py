# Checks exercise 36. Run: python check.py   (checks starter.py against the lesson's notes assistant and a fake model)
import contextlib, io, logging, os, sys, tempfile
import httpx
HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, "..", "..", "examples", "36")
sys.path.insert(0, os.path.dirname(HERE))
sys.path[0:0] = [APP, os.path.join(APP, "tests")]
from _check import Check, same

c = Check(__file__)


def api_client():
    from fastapi.testclient import TestClient
    from conftest import FakeModel
    from notes_app import api
    from notes_app.db import open_db
    from notes_app.ingest import ingest
    logging.getLogger("notes_app").disabled = True               # keep the check's output short
    path = os.path.join(tempfile.mkdtemp(), "check.db")
    model = FakeModel()
    ingest(open_db(path), model, os.path.join(APP, "notes"))

    def test_db():
        db = open_db(path)
        yield db
        db.close()
    api.app.dependency_overrides = {api.get_db: test_db, api.get_model: lambda: model}
    return TestClient(api.app)


def run(argv, http=None):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stderr(err):
        code = c.load().main(argv, http or api_client(), out)
    return code, out.getvalue()


def failing_server():
    """An httpx.Client whose server always answers 502, like the notes assistant when the model fails."""
    return httpx.Client(base_url="http://notes", transport=httpx.MockTransport(
        lambda request: httpx.Response(502, json={"detail": "the model failed"})))


@c.test("build_parser reads the question and the options")
def _():
    a = c.load().build_parser().parse_args(["What", "is", "RAG?", "--stream", "--session", "ali"])
    same((a.question, a.stream, a.session, a.url), (["What", "is", "RAG?"], True, "ali", "http://localhost:8000"), "the parsed values")


@c.test("format_answer shows the answer and the sources")
def _():
    m = c.load()
    same(m.format_answer({"answer": "Yes.", "sources": ["a.md", "b.md"]}), "Yes.\n(sources: a.md, b.md)", "with two sources")
    same(m.format_answer({"answer": "I don't know.", "sources": []}), "I don't know.\n(sources: none)", "with no sources")


@c.test("ask calls /ask on the notes assistant")
def _():
    same(c.load().ask(api_client(), "t", "What does the temperature change?"), "From your notes: [1]\n(sources: ai.md)", "ask(...)")


@c.test("stream writes the pieces and returns the whole answer")
def _():
    out = io.StringIO()
    got = c.load().stream(api_client(), "t", "What is an embedding?", out)
    same((got, out.getvalue()), ("From your notes: [1]", "From your notes: [1]\n"), "(return value, what was written)")


@c.test("main returns 0, 1 or 2")
def _():
    same(run(["What", "does", "the", "temperature", "change?"]), (0, "From your notes: [1]\n(sources: ai.md)\n"), "a normal question")
    same(run(["What", "is", "an", "embedding?", "--stream"]), (0, "From your notes: [1]\n"), "with --stream")
    same(run(["Where", "is", "the", "key?"], failing_server())[0], 1, "the status when the server answers 502")
    same(run([])[0], 2, "the status with no question")


c.done()
