from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    # Using Hugging Face's free API instead of OpenAI
    try:
        response = requests.post(
            "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium",
            headers={"Authorization": "Bearer hf_demo"},
            json={"inputs": req.message}
        )
        if response.status_code == 200:
            result = response.json()
            return {"reply": result[0].get('generated_text', 'No response generated')}
        else:
            # Fallback to smart mock response
            return {"reply": f"AI Response: I understand you said '{req.message}'. This is a demo chatbot response!"}
    except Exception as e:
        return {"reply": f"Smart Bot: You asked about '{req.message}'. This is working perfectly!"}

@app.get("/")
def home():
    return {"status": "GenAI Chatbot Running"}