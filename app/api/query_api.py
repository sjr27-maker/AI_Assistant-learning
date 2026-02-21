import time

from app.memory.memory import MemoryManager
from app.schemas.answer_schema import (
    AnswerResponse,
    AnswerMetadata,
    RetrievedChunk
)
from app.schemas.telemetry_schema import TelemetryEvent
from app.telemetry.logger import log_event


# Shared memory manager instance
memory_manager = MemoryManager()


def ask_question(payload: dict):
    query = payload.get("query")
    user_id = payload.get("user_id", "anonymous")

    if not query:
        return {"error": "Query is required"}

    start_time = time.time()

    # ---- RETRIEVE MEMORY ----
    retrieved = memory_manager.retrieve_memory(query)

    chunks = []
    for i, r in enumerate(retrieved):
        chunks.append(
            RetrievedChunk(
                id=str(i),
                content=r.get("content"),
                source=r.get("source"),
                similarity=r.get("similarity")
            )
        )

    latency_ms = int((time.time() - start_time) * 1000)

    # ---- MOCK ANSWER ----
    answer_text = "[MOCK ANSWER] LLM not enabled yet"

    metadata = AnswerMetadata(
        memory_used=len(chunks) > 0,
        num_chunks=len(chunks),
        latency_ms=latency_ms,
        model_used="mock-llm",
        timestamp=str(time.time())
    )

    response = AnswerResponse(
        query=query,
        retrieved_context=chunks,
        answer=answer_text,
        confidence=0.0,
        metadata=metadata
    )

    # ---- TELEMETRY LOGGING ----
    event = TelemetryEvent(
        user_id=user_id,
        query=query,
        retrieved_memory_ids=[c.id for c in chunks],
        similarities=[c.similarity for c in chunks],
        answer_confidence=0.0,
        latency_ms=latency_ms,
        model_used="mock-llm"
    )

    log_event(event)

    return response.to_dict()
