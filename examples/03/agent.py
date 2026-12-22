class EchoModel:
    def generate(self, prompt):
        return f"(echo) {prompt.splitlines()[-1]}"


class PoliteModel:
    def generate(self, prompt):
        return "Thank you for asking! " + prompt.splitlines()[-1]


class Memory:
    def __init__(self, limit=4):
        self.items, self.limit = [], limit

    def add(self, text):
        self.items = (self.items + [text])[-self.limit:]

    def __len__(self):
        return len(self.items)


class Agent:                                         # composition: an Agent HAS a model, memory and tools
    def __init__(self, model, memory, tools):
        self.model, self.memory, self.tools = model, memory, tools

    def run(self, task):
        if task in self.tools:                       # a tool answers without the model
            result = self.tools[task]()
        else:                                        # delegation: the model does the work
            result = self.model.generate("\n".join(self.memory.items + [task]))
        self.memory.add(task)
        return result


agent = Agent(EchoModel(), Memory(), {"time": lambda: "12:00"})
print(agent.run("Hello"), "|", agent.run("time"))
agent.model = PoliteModel()                          # swap the strategy while it runs
print(agent.run("What is RAG?"), "|", len(agent.memory), "things remembered")
