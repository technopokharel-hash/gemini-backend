from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("AIzaSyAwAnMWrd19cEI2e1Oxd2wVjtrJBWik2xY"))
model = genai.GenerativeModel("gemini-1.5-flash")

app = FastAPI()

class Message(BaseModel):
    text: str

@app.post("/chat")
async def chat(msg: Message):
    response = model.generate_content(msg.text)
    return {"reply": response.text}
