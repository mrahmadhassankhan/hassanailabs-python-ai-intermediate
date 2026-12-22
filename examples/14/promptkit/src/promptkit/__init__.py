"""promptkit: reusable prompts for AI apps."""
from importlib.metadata import version

PROMPTS = {
    "summarise": "Summarise the text below in {n} bullet points.\n\n{text}",
    "classify": "Pick one label from: {labels}. Answer with the label only.\n\n{text}",
    "translate": "Translate the text below into {language}.\n\n{text}",
}


def render(name, **values):
    return PROMPTS[name].format(**values)


__version__ = version("promptkit")              # read from the installed package's metadata
