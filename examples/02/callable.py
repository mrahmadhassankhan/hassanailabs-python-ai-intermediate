class PracticeModel:
    def __init__(self, name):
        self.name = name
        self.settings = {"temperature": 0.7, "top_k": 40}

    def __call__(self, prompt):               # model("hi") works like a function
        return f"[{self.name}] You said: {prompt}"

    def __getattr__(self, key):               # only runs when normal lookup FAILS
        if key in self.settings:
            return self.settings[key]
        raise AttributeError(f"PracticeModel has no setting {key!r}")


model = PracticeModel("practice")
print(model("hello"))
print(model.temperature, model.top_k, callable(model))
print(model.name)                             # a normal attribute: __getattr__ is not called
