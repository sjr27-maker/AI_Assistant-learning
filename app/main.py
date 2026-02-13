from fastapi import FastAPI
from app.api.chat import router as chat_router

app = FastAPI(title="AI Tutor Backend")

app.include_router(chat_router)
from app.api.memory import router as memory_router

app.include_router(memory_router)
