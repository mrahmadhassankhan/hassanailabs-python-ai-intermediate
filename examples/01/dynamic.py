class Settings:
    def __init__(self):
        self.model = "gemini-flash"
        self.temperature = 0.7


s = Settings()
field = "temperature"                     # the name of an attribute, as text
print(getattr(s, field))                  # same as s.temperature
setattr(s, field, 0.2)                    # same as s.temperature = 0.2
print(s.temperature)
print(hasattr(s, "top_k"))                # is there an attribute with this name?
print(getattr(s, "top_k", 40))            # a default instead of an AttributeError
delattr(s, "temperature")                 # same as del s.temperature
print(vars(s))

changes = {"model": "practice", "temperature": 0.9}
for key, value in changes.items():        # apply settings that arrive as a dict
    setattr(s, key, value)
print(vars(s))
