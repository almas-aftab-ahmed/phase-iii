from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware
from backend.auth.middleware import AuthMiddleware
from backend.api import chat

app = FastAPI(title="Todo AI Chatbot")

# Add the authentication middleware globally
app.add_middleware(AuthMiddleware)

# Include the chat router
app.include_router(chat.router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Welcome to the Todo AI Chatbot API"}
