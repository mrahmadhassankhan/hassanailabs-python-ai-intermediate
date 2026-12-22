# Exercise 13: providers as plug-in modules, and settings from a .env file
# Replace each "raise NotImplementedError". Run: python check.py
import importlib
import sys


def load_provider(name):
    """Import the module providers.<name> with importlib and return an object of its Provider class.
    load_provider("echo").reply("hi") gives "echo: hi"."""
    raise NotImplementedError


def is_loaded(module_name):
    """True if a module with this full name (for example "providers.echo") has been imported already."""
    raise NotImplementedError


def public_names(module):
    """The module's __all__ as a list, if it has one. Otherwise every name in dir(module) that does not start
    with "_", sorted."""
    raise NotImplementedError


def read_env(text):
    """Turn the text of a .env file into a dict. Skip empty lines and lines that start with "#".
    Split each line at the FIRST "=" and strip spaces around the key and the value.
    'AI_MODEL = practice' gives {"AI_MODEL": "practice"}."""
    raise NotImplementedError


def settings(env):
    """From a dict like the one read_env returns, give {"model": ..., "temperature": ...}.
    Defaults: model "practice", temperature 0.7. The temperature is a float."""
    raise NotImplementedError
