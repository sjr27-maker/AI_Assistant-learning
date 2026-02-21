import faiss
import pickle
import os
import numpy as np


class VectorStore:
    def __init__(self, dim=384, path="app/storage/faiss_index"):
        self.dim = dim
        self.path = path
        self.index_file = os.path.join(path, "index.faiss")
        self.meta_file = os.path.join(path, "meta.pkl")

        os.makedirs(path, exist_ok=True)

        self.index = faiss.IndexFlatL2(dim)
        self.metadata_store = []

        if os.path.exists(self.index_file):
            self.index = faiss.read_index(self.index_file)

        if os.path.exists(self.meta_file):
            with open(self.meta_file, "rb") as f:
                self.metadata_store = pickle.load(f)

    def add(self, embedding, metadata: dict):
        vec = np.array([embedding]).astype("float32")
        self.index.add(vec)
        self.metadata_store.append(metadata)
        self._persist()

    def search(self, embedding, k=5):
        vec = np.array([embedding]).astype("float32")
        distances, indices = self.index.search(vec, k)

        results = []
        for i, idx in enumerate(indices[0]):
            if idx == -1:
                continue
            results.append({
                "similarity": float(distances[0][i]),
                **self.metadata_store[idx]
            })
        return results

    def _persist(self):
        faiss.write_index(self.index, self.index_file)
        with open(self.meta_file, "wb") as f:
            pickle.dump(self.metadata_store, f)

    # -------- INSPECTION METHODS --------

    def get_all_memories(self):
        return self.metadata_store

    def get_memories_by_user(self, user_id):
        return [m for m in self.metadata_store if m.get("user_id") == user_id]

    def stats(self):
        return {
            "total_vectors": len(self.metadata_store),
            "dimension": self.dim,
            "sources": list(set(m.get("source") for m in self.metadata_store))
        }
