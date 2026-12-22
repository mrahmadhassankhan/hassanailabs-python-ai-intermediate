"""A chat API that holds the key:  uvicorn chat_api:app --port 8000"""
import json
import os
from typing import Literal

import httpx
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

BASE = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com") + "/v1beta/models"
app = FastAPI(title="Chat API")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["POST"], allow_headers=["*"])


class ChatIn(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    model: Literal["gemini-2.5-flash", "gemini-2.5-pro"] = "gemini-2.5-flash"
    temperature: float = Field(0.7, ge=0, le=2)


class ChatOut(BaseModel):
    answer: str
    model: str
    tokens: int


async def get_client():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise HTTPException(500, "the server has no API key")
    async with httpx.AsyncClient(base_url=BASE, headers={"x-goog-api-key": key}, timeout=60) as client:
        yield client


def request_body(req):
    return {"contents": [{"parts": [{"text": req.message}]}], "generationConfig": {"temperature": req.temperature}}


@app.post("/chat", response_model=ChatOut)
async def chat(req: ChatIn, client: httpx.AsyncClient = Depends(get_client)):
    r = await client.post(f"/{req.model}:generateContent", json=request_body(req))
    if r.status_code == 429:
        raise HTTPException(503, "the model is busy, try again in a moment")
    if r.is_error:
        raise HTTPException(502, f"the model answered {r.status_code}")
    data = r.json()
    return ChatOut(answer=data["candidates"][0]["content"]["parts"][0]["text"], model=req.model,
                   tokens=data["usageMetadata"]["totalTokenCount"])


@app.post("/chat/stream")
async def chat_stream(req: ChatIn, client: httpx.AsyncClient = Depends(get_client)):
    async def pieces():
        async with client.stream("POST", f"/{req.model}:streamGenerateContent?alt=sse", json=request_body(req)) as r:
            async for line in r.aiter_lines():
                if line.startswith("data: "):
                    yield json.loads(line[6:])["candidates"][0]["content"]["parts"][0]["text"]
    return StreamingResponse(pieces(), media_type="text/plain")
