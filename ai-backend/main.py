from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
from fastapi.middleware.cors import CORSMiddleware
import os

# 1. Setup API Key safely
# Do NOT paste the string inside os.getenv(). 
# Render will inject the key into the environment for you.
api_key = os.getenv("AIzaSyAwAnMWrd19cEI2e1Oxd2wVjtrJBWik2xY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

app = FastAPI()

# 2. Add CORS Middleware (Essential for Frontend-to-Backend communication)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    text: str

@app.get("/")
def home():
    return {"status": "Backend is running!"}

@app.post("/chat")
async def chat(msg: Message):
    try:
        response = model.generate_content(msg.text)
        return {"reply": response.text}
    except Exception as e:
        return {"error": str(e)}