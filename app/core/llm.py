from app.schemas.answer_schema import (
    AnswerResponse,
    AnswerMetadata,
    RetrievedChunk
)
import time


def mock_generate_answer(query: str, retrieved_chunks: list):
    start = time.time()

    answer = f"[MOCK ANSWER] This is a placeholder response for: {query}"

    metadata = AnswerMetadata(
        memory_used=len(retrieved_chunks) > 0,
        num_chunks=len(retrieved_chunks),
        latency_ms=int((time.time() - start) * 1000),
        model_used="mock-llm",
        timestamp=str(time.time())
    )

    response = AnswerResponse(
        query=query,
        retrieved_context=retrieved_chunks,
        answer=answer,
        confidence=0.0,
        metadata=metadata
    )

    return response
