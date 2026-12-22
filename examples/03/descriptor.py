class Range:
    """A descriptor: an object that controls one attribute of ANOTHER class."""

    def __init__(self, low, high):
        self.low, self.high = low, high

    def __set_name__(self, owner, name):           # Python tells it the attribute's name
        self.name = "_" + name

    def __get__(self, obj, objtype=None):           # runs on config.temperature
        return getattr(obj, self.name)

    def __set__(self, obj, value):                  # runs on config.temperature = 3
        if not self.low <= value <= self.high:
            raise ValueError(f"{self.name[1:]} must be between {self.low} and {self.high}")
        setattr(obj, self.name, value)


class Config:
    temperature = Range(0, 2)                       # one line per checked setting
    top_p = Range(0, 1)

    def __init__(self, temperature, top_p):
        self.temperature, self.top_p = temperature, top_p


c = Config(0.7, 0.9)
print(c.temperature, c.top_p)
try:
    c.top_p = 1.5
except ValueError as e:
    print("Refused:", e)
print(hasattr(property, "__get__"), type(Config), type(type))   # property is a descriptor; type is a metaclass
