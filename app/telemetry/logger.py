import json, os

LOG_PATH = "app/storage/telemetry.jsonl"
os.makedirs("app/storage", exist_ok=True)

def log_event(event):
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(event.to_dict()) + "\n")
