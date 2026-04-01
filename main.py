from fastapi import FastAPI
import requests
import os
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    role: str
    content:str

class ChatRequest(BaseModel):
    messages: list[Message]
    system_prompt: str = "You are a helpful assistant"
    temperature: float = 0.7



@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.post("/chat")
def chat(req:ChatRequest):
    def generate():
     
        all_messages = [
            {"role": "system", "content":req.system_prompt},
            *[{"role":m.role, "content": m.content} for m in req.messages]
        ]

        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model" : "llama3",
                "messages":all_messages,
                "temperature": req.temperature,
                "stream": True
            },
            stream=True
        )

        for line in response.iter_lines():
            if line:
                import json
                data = json.loads(line.decode("utf-8"))
                if "message" in data and "content" in data["message"]:
                    yield data["message"]["content"]

    return StreamingResponse(generate(), media_type="text_plain")


@app.get("/about")
def about():
    return {"app":"my first fastapi project"}


