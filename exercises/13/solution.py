# Exercise 13: providers as plug-in modules, and settings from a .env file
# A solution. Run: python check.py solution.py
import importlib
import sys


def load_provider(name):
    """Import the module providers.<name> with importlib and return an object of its Provider class."""
    module = importlib.import_module(f"providers.{name}")
    return module.Provider()


def is_loaded(module_name):
    """True if a module with this full name has been imported already."""
    return module_name in sys.modules


def public_names(module):
    """The module's __all__, or its names without a leading underscore, sorted."""
    if hasattr(module, "__all__"):
        return list(module.__all__)
    return sorted(n for n in dir(module) if not n.startswith("_"))


def read_env(text):
    """Turn the text of a .env file into a dict."""
    values = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def settings(env):
    """Model and temperature, with defaults."""
    return {"model": env.get("AI_MODEL", "practice"),
            "temperature": float(env.get("AI_TEMPERATURE", "0.7"))}
