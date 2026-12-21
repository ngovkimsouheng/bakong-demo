from typing import Literal

from fastapi import FastAPI, Query, Response
from pydantic import BaseModel
from starlette.responses import FileResponse

from khqr.generate import generate,  md5

app = FastAPI()

class GenerateKhqrRequest(BaseModel):
    currency: str = "KHR"
    amount: float


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.post("/api/v1/khqr")
async def khqr(data: GenerateKhqrRequest):
    qr = generate("", amount=data.amount, currency=data.currency)
    md = md5(qr)
    return FileResponse("qr.png", media_type="image/png", filename=md)


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
