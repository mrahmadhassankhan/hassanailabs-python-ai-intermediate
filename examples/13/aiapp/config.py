import os

from dotenv import load_dotenv


class Settings:
    """Settings come from the environment, never from the code."""

    def __init__(self):
        load_dotenv()                                   # reads .env into os.environ (if the file exists)
        self.model = os.getenv("AI_MODEL", "practice")
        self.temperature = float(os.getenv("AI_TEMPERATURE", "0.7"))
        self.key = os.getenv("GEMINI_API_KEY", "")

    def __repr__(self):
        shown = self.key[:4] + "..." if self.key else "missing"
        return f"Settings(model={self.model!r}, temperature={self.temperature}, key={shown})"
