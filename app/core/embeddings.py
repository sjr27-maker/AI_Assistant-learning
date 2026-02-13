from sentence_transformers import SentenceTransformer
import numpy as np

class EmbeddingModel:
    def __init__(self):
        # Lightweight, fast, very good for semantic search
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed_text(self, text: str) -> np.ndarray:
        """
        Convert text into a vector embedding
        """
        embedding = self.model.encode(text)
        return np.array(embedding, dtype="float32")
