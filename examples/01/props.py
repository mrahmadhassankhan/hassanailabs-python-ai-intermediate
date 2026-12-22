class Temperature:
    def __init__(self, value):
        self.value = value                  # this line already runs the setter below

    @property
    def value(self):                        # read: t.value
        return self._value

    @value.setter
    def value(self, new):                   # write: t.value = 1.5
        if not 0 <= new <= 2:
            raise ValueError(f"temperature must be between 0 and 2, not {new}")
        self._value = new

    @property
    def label(self):                        # computed and read-only: no setter
        return "creative" if self._value > 1 else "focused"


t = Temperature(0.3)
print(t.value, t.label)
t.value = 1.4
print(t.value, t.label)
try:
    t.value = 5
except ValueError as e:
    print("Refused:", e)
