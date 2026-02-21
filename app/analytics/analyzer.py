import json
from collections import defaultdict
from statistics import mean

LOG_FILE = "app/storage/telemetry.jsonl"


class TelemetryAnalyzer:

    def __init__(self):
        self.events = []
        self._load()

    def _load(self):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            for line in f:
                self.events.append(json.loads(line))

    # -------- BASIC STATS --------

    def queries_per_user(self):
        counts = defaultdict(int)
        for e in self.events:
            counts[e["user_id"]] += 1
        return dict(counts)

    def average_latency(self):
        return mean(e["latency_ms"] for e in self.events)

    # -------- LEARNING SIGNALS --------

    def repetition_rate(self):
        """
        Detects repeated queries by user (confusion signal)
        """
        seen = defaultdict(set)
        repeats = defaultdict(int)

        for e in self.events:
            if e["query"] in seen[e["user_id"]]:
                repeats[e["user_id"]] += 1
            seen[e["user_id"]].add(e["query"])

        return dict(repeats)

    def similarity_bands(self):
        """
        Groups similarity scores into bands
        """
        bands = {
            "low": 0,
            "medium": 0,
            "high": 0
        }

        for e in self.events:
            for s in e["similarities"]:
                if s < 0.3:
                    bands["low"] += 1
                elif s < 0.6:
                    bands["medium"] += 1
                else:
                    bands["high"] += 1

        return bands

    def memory_usage_rate(self):
        """
        How often memory retrieval was useful
        """
        used = sum(1 for e in self.events if e["retrieved_memory_ids"])
        total = len(self.events)
        return used / total if total else 0.0
