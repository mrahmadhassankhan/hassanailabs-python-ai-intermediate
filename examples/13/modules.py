import sys

import aiapp.prompts as prompts

print(type(prompts))                                # a module is an object
print(prompts.__name__, "from", prompts.__file__.split("examples/")[-1])
print("aiapp.prompts" in sys.modules)               # loaded once, kept in sys.modules

import aiapp.prompts                                # a second import does NOT run the file again
print(aiapp.prompts is prompts)

print(sys.path[0].split("/")[-1])                   # 1st place Python looks: the script's folder
print(len(sys.path), "folders in sys.path")
print([p.split("/")[-1] for p in sys.path if p.endswith("site-packages")])
