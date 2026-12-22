# Bonus 13: discover every provider module in the providers package.
import importlib
import pkgutil

import providers


def discover():
    found = {}
    for info in pkgutil.iter_modules(providers.__path__):        # every module file inside the package
        module = importlib.import_module(f"providers.{info.name}")
        if hasattr(module, "Provider"):
            found[info.name] = module.Provider()
    return found


if __name__ == "__main__":
    for name, provider in discover().items():
        print(f"{name:8} -> {provider.reply('hello')}")
