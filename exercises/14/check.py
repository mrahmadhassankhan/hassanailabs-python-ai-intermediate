# Checks exercise 14. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("read_project reads name, version, dependencies and scripts")
def _():
    m = c.load()
    got = m.read_project(m.PYPROJECT)
    same(got, {"name": "promptkit", "version": "1.4.2", "dependencies": ["httpx>=0.28", "python-dotenv~=1.0"],
               "scripts": {"promptkit": "promptkit.cli:main"}}, "read_project(PYPROJECT)")
    same(m.read_project('[project]\nname = "x"\nversion = "0.1.0"\n')["scripts"], {}, "scripts with no [project.scripts]")


@c.test("parse_requirement splits name, operator and version")
def _():
    m = c.load()
    same([m.parse_requirement(r) for r in ["httpx>=0.28", "python-dotenv~=1.0", "numpy==2.5.5", "pandas"]],
         [("httpx", ">=", "0.28"), ("python-dotenv", "~=", "1.0"), ("numpy", "==", "2.5.5"), ("pandas", "", "")],
         "the four parsed requirements")


@c.test("version_tuple compares 1.10 above 1.9")
def _():
    m = c.load()
    same(m.version_tuple("1.4.2"), (1, 4, 2), 'version_tuple("1.4.2")')
    same(m.version_tuple("1.10") > m.version_tuple("1.9"), True, 'version_tuple("1.10") > version_tuple("1.9")')


@c.test("allows handles ==, >= and ~= like pip")
def _():
    m = c.load()
    cases = [("==", "2.5.5", "2.5.5"), ("==", "2.5.5", "2.5.6"), (">=", "0.28", "0.29"), (">=", "0.28", "0.27"),
             ("~=", "1.4", "1.9"), ("~=", "1.4", "2.0"), ("~=", "1.4.2", "1.4.9"), ("~=", "1.4.2", "1.5.0"), ("", "", "9.9")]
    same([m.allows(*x) for x in cases], [True, False, True, False, True, False, True, False, True],
         "allows(...) for nine cases")


@c.test("bump follows semantic versioning")
def _():
    m = c.load()
    same([m.bump("1.4.2", p) for p in ("major", "minor", "patch")], ["2.0.0", "1.5.0", "1.4.3"],
         'bump("1.4.2", ...) for major, minor and patch')


c.done()
