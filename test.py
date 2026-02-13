from app.memory.vector_store import VectorStore
vs = VectorStore()
vs.add([0.1]*384, {"content": "Test memory", "user_id": "u1"})
print(vs.search([0.1]*384))
print(vs.get_all("u1"))
