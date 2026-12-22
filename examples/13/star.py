from aiapp.prompts import *                         # only the names in __all__

print(build_prompt("hi").splitlines()[-1])
print("SYSTEM" in dir(), "_clean" in dir())
