class EchoModel:
    def generate(self, prompt):
        return prompt


class FakeModelForTests:                     # no shared parent class at all
    def generate(self, prompt):
        return "fixed answer"


def answer(model, question):                 # only needs .generate()
    return model.generate(question)


for m in [EchoModel(), FakeModelForTests()]:
    print(type(m).__name__, "->", answer(m, "What is Python?"))
