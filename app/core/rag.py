from app.core.embeddings import EmbeddingModel
from app.memory.vector_store import VectorStore
from app.core.llm import LLMEngine


class RAGPipeline:
    def __init__(self):
        self.embedder = EmbeddingModel()
        self.vector_store = VectorStore()
        self.llm = LLMEngine()

    def answer(self, user_id: str, question: str) -> str:
        # 1. Embed the question
        query_vector = self.embedder.embed_text(question)

        # 2. Retrieve relevant memories
        memories = self.vector_store.search(query_vector, k=5)

        # 3. Build context block
        context = ""
        for m in memories:
            if m.get("user_id") == user_id:
                context += f"- {m.get('content')}\n"

        if not context:
            context = "No prior relevant memory."

        # 4. Build final prompt
        prompt = f"""
You are an AI tutor.

Student context:
{context}

Question:
{question}

Explain clearly and step-by-step.
"""

        # 5. Generate response
        return self.llm.generate(prompt)
