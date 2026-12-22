"""Exercise 30: a summarise API.   uvicorn starter:app --port 8000
Fill in the five TODOs, then run: python check.py"""
import os

import httpx
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Summarise API")


class SummariseIn(BaseModel):
    # TODO 1: text, a str of 1 to 5000 characters; sentences, an int from 1 to 5 with the default 2. Use Field.
    pass


class SummariseOut(BaseModel):
    summary: str
    tokens: int


def get_key():
    # TODO 2: return GEMINI_API_KEY from the environment, or raise HTTPException(500, ...) when it is missing.
    raise NotImplementedError


@app.get("/health")
def health():
    # TODO 3: return {"status": "ok"}
    raise NotImplementedError


@app.post("/summarise", response_model=SummariseOut)
def summarise(req: SummariseIn, key: str = Depends(get_key)):
    # TODO 4: POST "Summarise in {sentences} sentences. Text: {text}" to
    # {AI_BASE_URL}/v1beta/models/gemini-2.5-flash:generateContent with the key, and return a SummariseOut.
    # TODO 5: a 429 from the model becomes HTTPException(503, ...); any other error status becomes 502.
    raise NotImplementedError
