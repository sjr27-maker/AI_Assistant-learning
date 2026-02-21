from app.memory.vector_store import VectorStore
from sentence_transformers import SentenceTransformer


class MemoryManager:
    def __init__(self):
        self.store = VectorStore()
        self.encoder = SentenceTransformer("all-MiniLM-L6-v2")

    def add_memory(self, content: str, user_id: str, source="user"):
        embedding = self.encoder.encode(content).tolist()

        metadata = {
            "content": content,
            "user_id": user_id,
            "source": source
        }

        self.store.add(embedding, metadata)

    def retrieve_memory(self, query: str, k=5):
        embedding = self.encoder.encode(query).tolist()
        return self.store.search(embedding, k)
