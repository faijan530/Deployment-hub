
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.chatbot import generate_response


app = FastAPI(
    title="Gemini AI Chatbot API",
    description="API for Gemini AI Chatbot",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


@app.get("/")
def home():

    return {
        "message": "Gemini AI Chatbot API is running"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        answer = generate_response(request.message)

        return ChatResponse(
            response=answer
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
