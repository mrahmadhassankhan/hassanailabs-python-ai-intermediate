import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    api_key: str = field(default=os.getenv("GEMINI_API_KEY", ""), repr=False)   # on the server, never printed
    model: str = os.getenv("AI_MODEL", "gemini-2.5-flash")
    embed_model: str = os.getenv("AI_EMBED_MODEL", "gemini-embedding-001")
    db_path: str = os.getenv("NOTES_DB", "notes.db")
    threshold: float = 0.5                                          # below this, the notes do not cover the question
    top_k: int = 2


settings = Settings()
