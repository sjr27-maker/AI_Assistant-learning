from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.analytics.pattern_engine import analyze_patterns
from app.api.memory_api import (
    list_all_memories,
    memories_by_user,
    memory_stats
)
from app.api.query_api import ask_question

app = FastAPI(
    title="Learning Brain Backend",
    description="Telemetry-first backend for cognitive pattern discovery",
    version="0.1.0"
)

# Allow frontend (React) to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # lock later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------- MEMORY ENDPOINTS --------

@app.get("/memories")
def get_all_memories():
    return list_all_memories()

@app.get("/memories/{user_id}")
def get_memories_for_user(user_id: str):
    return memories_by_user(user_id)

@app.get("/stats")
def get_stats():
    return memory_stats()

@app.get("/analytics")
def analytics():
    return analyze_patterns()

# -------- QUESTION ENDPOINT --------

@app.post("/ask")
def ask(payload: dict):
    return ask_question(payload)
