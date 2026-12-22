"""The smallest FastAPI app:  uvicorn hello:app --port 8000"""
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"hello": "world"}


@app.get("/greet/{name}")                      # {name} is a path parameter
def greet(name: str, times: int = 1):          # times is a query parameter: /greet/Ali?times=2
    return {"greeting": " ".join([f"Hello, {name}!"] * times)}
