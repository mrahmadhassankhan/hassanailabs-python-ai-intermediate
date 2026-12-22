import sys

from aiapp import Settings, ask             # absolute import: the package by its name

question = " ".join(sys.argv[1:]) or "What is a module?"
print(Settings())
print(ask(question))
