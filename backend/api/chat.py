from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from backend.agents.todo_agent import todo_agent
from backend.auth.middleware import AuthMiddleware # Assuming AuthMiddleware is used globally

router = APIRouter()

class ChatRequest(BaseModel):
    user_id: str
    message: str

class ChatResponse(BaseModel):
    response: str

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    # For now, we assume user_id is passed directly.
    # In a real app, it would come from authenticated context.
    
    # Pass user message to the TodoAgent
    agent_response = await todo_agent.handle(request.message, request.user_id)
    
    return ChatResponse(response=agent_response)
