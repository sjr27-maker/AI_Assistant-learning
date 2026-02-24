import json
from collections import Counter

LOG_FILE = "app/storage/telemetry.jsonl"

def analyze_patterns():
    queries = []
    users = []

    with open(LOG_FILE, "r") as f:
        for line in f:
            data = json.loads(line)
            queries.append(data["query"])
            users.append(data["user_id"])

    return {
        "total_interactions": len(queries),
        "top_questions": Counter(queries).most_common(5),
        "active_users": Counter(users).most_common(5)
    }