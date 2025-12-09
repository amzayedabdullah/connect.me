from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Contact(BaseModel):
    name: str
    email: str
    message: str

@app.post("/api/contact")
def save_message(data: Contact):
    entry = data.dict()
    
    if not os.path.exists("messages.json"):
        with open("messages.json", "w") as f:
            json.dump([], f)

    with open("messages.json", "r") as f:
        old = json.load(f)

    old.append(entry)

    with open("messages.json", "w") as f:
        json.dump(old, f, indent=4)

    return {"status": "success", "message": "Message saved!"}
