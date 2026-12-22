class ModelConfig:
    """The settings sent with every request to an AI model."""
    __slots__ = ("_model", "_temperature", "max_tokens")
    MODELS = ("gemini-2.5-flash", "gemini-2.5-pro", "practice")   # class attribute

    def __init__(self, model, temperature=0.7, max_tokens=256):
        if model not in self.MODELS:
            raise ValueError(f"unknown model {model!r}")
        self._model = model
        self.temperature = temperature          # goes through the setter
        self.max_tokens = max_tokens

    @property
    def model(self):                            # read-only: no setter
        return self._model

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if not 0 <= value <= 2:
            raise ValueError("temperature must be between 0 and 2")
        self._temperature = value

    @classmethod
    def from_dict(cls, data):                   # settings from a JSON file
        return cls(data["model"], data.get("temperature", 0.7), data.get("max_tokens", 256))

    def to_request(self):                       # the generationConfig part of a Gemini request
        return {"temperature": self.temperature, "maxOutputTokens": self.max_tokens}


cfg = ModelConfig.from_dict({"model": "practice", "temperature": 0.2})
print(cfg.model, cfg.to_request())
try:
    cfg.temperature = 3
except ValueError as e:
    print("Refused:", e)
