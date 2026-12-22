# Exercise 14: read a project's pyproject.toml, and check versions the way pip does
# Replace each "raise NotImplementedError". Run: python check.py
import tomllib

PYPROJECT = """
[project]
name = "promptkit"
version = "1.4.2"
requires-python = ">=3.11"
dependencies = ["httpx>=0.28", "python-dotenv~=1.0"]

[project.optional-dependencies]
dev = ["pytest>=8.0"]

[project.scripts]
promptkit = "promptkit.cli:main"
"""


def read_project(text):
    """Parse the TOML text with tomllib.loads and return a dict with the keys "name", "version", "dependencies"
    (a list) and "scripts" (a dict, {} if there is no [project.scripts] table)."""
    raise NotImplementedError


def parse_requirement(req):
    """Split "httpx>=0.28" into ("httpx", ">=", "0.28"). The operator is one of "==", ">=", "~=".
    A name with no operator, such as "numpy", gives ("numpy", "", "")."""
    raise NotImplementedError


def version_tuple(v):
    """"1.4.2" -> (1, 4, 2). Compare versions as tuples of ints, never as strings ("1.10" > "1.9")."""
    raise NotImplementedError


def allows(op, wanted, installed):
    """True if the installed version meets the rule. "==": equal. ">=": at least. "~=": at least, AND the same
    numbers except the last one of `wanted` ("~=1.4" allows 1.4 to 1.x, "~=1.4.2" allows 1.4.2 to 1.4.x).
    An empty op allows any version."""
    raise NotImplementedError


def bump(version, part):
    """Semantic versioning. part is "major", "minor" or "patch". bump("1.4.2", "minor") gives "1.5.0":
    the parts after the bumped one go back to 0."""
    raise NotImplementedError
