"""aiapp: a small AI app, split into modules."""
from .chat import ask
from .config import Settings

__all__ = ["ask", "Settings"]
__version__ = "0.1.0"
