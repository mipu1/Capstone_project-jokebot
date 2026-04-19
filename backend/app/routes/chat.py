# from fastapi import APIRouter
# import google.generativeai as genai
# import os

# router = APIRouter()

# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
# model = genai.GenerativeModel("gemini-pro")

# @router.post("/chat")
# async def chat(prompt: str):
#     response = model.generate_content(
#         f"Kerro hauska vitsi tästä: {prompt}"
#     )
#     return {"response": response.text}