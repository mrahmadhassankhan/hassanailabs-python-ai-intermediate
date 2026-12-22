# Exercise 14: read a project's pyproject.toml, and check versions the way pip does
# A solution. Run: python check.py solution.py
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
    """The parts of [project] that a tool needs."""
    project = tomllib.loads(text)["project"]
    return {"name": project["name"], "version": project["version"],
            "dependencies": project.get("dependencies", []), "scripts": project.get("scripts", {})}


def parse_requirement(req):
    """("httpx", ">=", "0.28")"""
    for op in ("==", ">=", "~="):
        if op in req:
            name, wanted = req.split(op, 1)
            return name.strip(), op, wanted.strip()
    return req.strip(), "", ""


def version_tuple(v):
    """"1.4.2" -> (1, 4, 2)"""
    return tuple(int(x) for x in v.split("."))


def allows(op, wanted, installed):
    """Does the installed version meet the rule?"""
    if not op:
        return True
    w, i = version_tuple(wanted), version_tuple(installed)
    if op == "==":
        return i == w
    if op == ">=":
        return i >= w
    return i >= w and i[:len(w) - 1] == w[:-1]          # "~=": the same numbers except the last one


def bump(version, part):
    """Semantic versioning: MAJOR.MINOR.PATCH"""
    major, minor, patch = version_tuple(version)
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"
