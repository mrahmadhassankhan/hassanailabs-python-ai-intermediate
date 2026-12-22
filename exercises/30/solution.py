"""Exercise 30 (solution): a summarise API.   uvicorn solution:app --port 8000"""
import os

import httpx
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Summarise API")


class SummariseIn(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    sentences: int = Field(2, ge=1, le=5)


class SummariseOut(BaseModel):
    summary: str
    tokens: int


def get_key():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise HTTPException(500, "the server has no API key")
    return key


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/summarise", response_model=SummariseOut)
def summarise(req: SummariseIn, key: str = Depends(get_key)):
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    prompt = f"Summarise in {req.sentences} sentences. Text: {req.text}"
    r = httpx.post(f"{base}/v1beta/models/gemini-2.5-flash:generateContent",
                   json={"contents": [{"parts": [{"text": prompt}]}]}, headers={"x-goog-api-key": key}, timeout=60)
    if r.status_code == 429:
        raise HTTPException(503, "the model is busy")
    if r.is_error:
        raise HTTPException(502, f"the model answered {r.status_code}")
    data = r.json()
    return SummariseOut(summary=data["candidates"][0]["content"]["parts"][0]["text"],
                        tokens=data["usageMetadata"]["totalTokenCount"])
