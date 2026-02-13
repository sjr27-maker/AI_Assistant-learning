from fastapi import APIRouter
from pydantic import BaseModel
from app.memory.vector_store import VectorStore
from app.core.embeddings import EmbeddingModel

router = APIRouter()
vector_store = VectorStore()
embedder = EmbeddingModel()

class MemoryRequest(BaseModel):
    user_id: str
    content: str

class MemoryResponse(BaseModel):
    status: str

@router.post("/memory", response_model=MemoryResponse)
def add_memory(req: MemoryRequest):
    embedding = embedder.embed_text(req.content)
    vector_store.add(
        embedding,
        {"content": req.content, "user_id": req.user_id}
    )
    return {"status": "stored"}

@router.get("/memory/{user_id}")
def get_memory(user_id: str):
    return vector_store.get_all(user_id)
