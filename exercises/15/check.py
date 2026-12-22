# Checks exercise 15. Run: python check.py   (checks the tests in starter.py)
# Good tests pass with the real client.py, and FAIL with each broken client in bugs/.
import os, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check

c = Check(__file__)


def run_tests(client_file):
    """Copy your test file and one client into a temporary folder, run pytest there, return (passed, failed)."""
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(c.target, os.path.join(tmp, "test_yours.py"))
        shutil.copy(os.path.join(c.dir, client_file), os.path.join(tmp, "client.py"))
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_yours.py"],
                           cwd=tmp, capture_output=True, text=True, timeout=60)
    passed = sum(int(n) for n in re.findall(r"(\d+) passed", r.stdout))
    failed = sum(int(n) for n in re.findall(r"(\d+) (?:failed|errors?)", r.stdout))
    return passed, failed


good = {}


@c.test("your four tests pass with the real client.py")
def _():
    good["result"] = passed, failed = run_tests("client.py")
    if passed < 4 or failed:
        raise AssertionError(f"expected 4 passed and 0 failed, but got {passed} passed and {failed} failed")


for bug, what in [("no_key_header", "a client that forgets the x-goog-api-key header"),
                  ("wrong_part", "a client that reads the wrong part of the reply"),
                  ("no_key_check", "a client that never checks the key"),
                  ("no_retry", "a client that does not retry a 500")]:
    def check(bug=bug):
        if good.get("result", (0, 1))[1] or good["result"][0] < 4:
            raise AssertionError("first make your tests pass with the real client.py")
        passed, failed = run_tests(os.path.join("bugs", bug + ".py"))
        if not failed:
            raise AssertionError("all your tests passed with the broken client: none of them noticed the bug")
    c.test(f"your tests catch {what}")(check)

c.done()
