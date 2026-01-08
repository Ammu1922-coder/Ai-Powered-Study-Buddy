from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os
from dotenv import load_dotenv
from langgraph_workflow import process_study_query

load_dotenv()

app = FastAPI(title="AI Study Buddy API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    intent: Optional[str] = None


@app.get("/")
async def root():
    return {"message": "AI Study Buddy API is running"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        result = process_study_query(request.message, request.conversation_id)
        return ChatResponse(
            response=result["response"],
            conversation_id=result["conversation_id"],
            intent=result.get("intent")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
