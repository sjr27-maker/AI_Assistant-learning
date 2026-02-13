from fastapi import APIRouter
from pydantic import BaseModel
from app.core.rag import RAGPipeline

router = APIRouter()
rag = RAGPipeline()

class ChatRequest(BaseModel):
    user_id: str
    question: str

class ChatResponse(BaseModel):
    answer: str

@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    answer = rag.answer(req.user_id, req.question)
    return {"answer": answer}
