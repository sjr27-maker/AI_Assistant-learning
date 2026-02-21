from typing import List, Dict, Any
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class RetrievedChunk:
    id: str
    content: str
    source: str
    similarity: float


@dataclass
class AnswerMetadata:
    memory_used: bool
    num_chunks: int
    latency_ms: int
    model_used: str
    timestamp: str


@dataclass
class AnswerResponse:
    query: str
    retrieved_context: List[RetrievedChunk]
    answer: str
    confidence: float
    metadata: AnswerMetadata

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
