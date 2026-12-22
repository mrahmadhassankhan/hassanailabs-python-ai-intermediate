import sys

import httpx

print("in a venv:", sys.prefix != sys.base_prefix)       # a venv has its own prefix
print(sys.prefix.split("/")[-1])
print(httpx.__file__.split(".venv/")[-1])               # installed packages live in site-packages
