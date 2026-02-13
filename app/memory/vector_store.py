import faiss
import numpy as np


class VectorStore:
    def __init__(self, dim: int = 384):
        """
        dim = embedding dimension
        384 is correct for sentence-transformers/all-MiniLM-L6-v2
        """
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []  # stores dicts like {content, user_id}

    def add(self, embedding: list, metadata: dict):
        """
        Add a vector + metadata
        """
        vector = np.array([embedding]).astype("float32")
        self.index.add(vector)
        self.metadata.append(metadata)

    def search(self, embedding: list, k: int = 5):
        """
        Search for top-k similar vectors
        """
        if self.index.ntotal == 0:
            return []

        vector = np.array([embedding]).astype("float32")
        distances, indices = self.index.search(vector, k)

        results = []
        for idx in indices[0]:
            if idx < len(self.metadata):
                results.append(self.metadata[idx])

        return results

    def get_all(self, user_id: str):
        """
        Get all memories for a user
        """
        return [
            m for m in self.metadata
            if m.get("user_id") == user_id
        ]

    def count(self):
        """
        Total stored memories
        """
        return self.index.ntotal
