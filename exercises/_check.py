"""Shared helper for every check.py. You do not need to read this file to do the exercises.

"python check.py" checks starter.py. "python check.py solution.py" checks the solution.
Every check prints PASS or FAIL in plain English, and a FAIL says what it expected and what it got.
"""
import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import traceback


class Check:
    def __init__(self, check_file):
        self.dir = os.path.dirname(os.path.abspath(check_file))
        name = sys.argv[1] if len(sys.argv) > 1 else "starter.py"
        self.target = os.path.join(self.dir, name)
        self.name = os.path.basename(self.target)
        self.tests = []
        self._module = None
        if not os.path.exists(self.target):
            print(f"FAIL  cannot find {self.name}. Check the file name and the folder you are in.")
            sys.exit(1)

    # ----- ways to look at the learner's file -----
    def run(self, stdin="", args=()):
        """Run the file with Python, like you do in the terminal. Returns everything it printed."""
        r = subprocess.run([sys.executable, self.name, *args], cwd=self.dir, input=stdin,
                           capture_output=True, text=True, timeout=30)
        if r.returncode != 0 and r.stderr:
            last = r.stderr.strip().splitlines()[-1]
            raise AssertionError(f"{self.name} stopped with an error: {last}")
        return r.stdout

    def load(self):
        """Import the file so its functions and classes can be tested. Its prints are hidden."""
        if self._module is None:
            spec = importlib.util.spec_from_file_location("learner_file", self.target)
            module = importlib.util.module_from_spec(spec)
            sys.path.insert(0, self.dir)
            with contextlib.redirect_stdout(io.StringIO()):
                spec.loader.exec_module(module)
            self._module = module
        return self._module

    # ----- writing checks -----
    def test(self, title):
        def add(fn):
            self.tests.append((title, fn))
            return fn
        return add

    def done(self):
        print(f"Checking {self.name} ...")
        passed = 0
        for title, fn in self.tests:
            try:
                fn()
            except AssertionError as e:
                msg = str(e) or "the result was not what the check expected"
                print(f"FAIL  {title}: {msg}")
            except NotImplementedError:
                print(f"FAIL  {title}: this part is still a TODO")
            except SyntaxError as e:
                print(f"FAIL  {title}: {self.name} has a SyntaxError on line {e.lineno}: {e.msg}")
            except Exception as e:  # any other error in the learner's code
                where = ""
                for frame in reversed(traceback.extract_tb(e.__traceback__)):
                    if os.path.basename(frame.filename) == self.name:
                        where = f" (line {frame.lineno})"
                        break
                print(f"FAIL  {title}: {type(e).__name__}: {e}{where}")
            else:
                passed += 1
                print(f"PASS  {title}")
        total = len(self.tests)
        print(f"{passed} of {total} checks pass." + (" Well done!" if passed == total else ""))
        sys.exit(0 if passed == total else 1)


def practice_server():
    """Start the practice AI server (practice/practice_ai.py) in the background. Returns its address."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(root, "practice"))
    import practice_ai
    server, url = practice_ai.start_in_thread()
    return url


def same(got, want, what="the result"):
    """Fails with a clear message when got is not want."""
    if got != want:
        raise AssertionError(f"expected {what} to be {want!r}, but got {got!r}")
