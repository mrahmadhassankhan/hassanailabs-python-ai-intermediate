# Exercise 3 explained

`ChatModel` is an abstract base class: `@abstractmethod complete` is a promise every concrete model must keep. Python
refuses to create a class that still has an abstract method, so a model that forgot `complete` fails at once, not
later in production. The shared code (`ask`, which cleans the prompt) is written once in the base class.

`__init_subclass__` runs every time a subclass is created. Here it records the subclass in `registry` under its
`name`, so `make("echo")` can pick a provider from a text setting, such as a value in a config file.

`FallbackModel` uses composition: it HAS other models instead of BEING one of them in a deeper inheritance tree. It is
still a `ChatModel`, so code that expects a model accepts it (polymorphism). This is how real AI apps stay up when one
provider is down: try the main model, and fall back to a second one.

Another way to write `complete`: collect the errors in a list and raise
`RuntimeError("all models failed")` from an `ExceptionGroup` of them (lesson 11), so the caller can see every reason.
