import google.generativeai as genai
from fastapi import FastAPI
from pydantic import BaseModel
import os
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash-lite")

class Prompt(BaseModel):
    prompt: str

@app.post("/chat")
async def chat(data: Prompt):

    prompts = {
        "dad": "Tell a classic dad joke",
        "chicken": "Tell a funny 'why did the chicken cross the road' joke",
        "dark": "Tell a dark humor joke (light, not offensive)"
    }

    prompt = prompts.get(data.prompt, "Tell a funny joke")

    response = model.generate_content(prompt)

    return {"response": response.text}