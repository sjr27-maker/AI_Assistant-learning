from dataclasses import dataclass, asdict
from typing import List
import time

@dataclass
class TelemetryEvent:
    user_id: str
    query: str
    retrieved_memory_ids: List[str]
    similarities: List[float]
    answer_confidence: float
    latency_ms: int
    model_used: str
    timestamp: float = time.time()

    def to_dict(self):
        return asdict(self)
