class Provider:
    registry = {}

    def __init_subclass__(cls, name, **kwargs):     # runs for every new SUBCLASS
        super().__init_subclass__(**kwargs)
        Provider.registry[name] = cls


class GeminiProvider(Provider, name="gemini"):
    pass


class PracticeProvider(Provider, name="practice"):
    pass


print(Provider.registry)
chosen = Provider.registry["practice"]()             # pick a class by its name, from a setting
print(type(chosen).__name__)
