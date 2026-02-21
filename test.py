from app.api.query_api import ask_question
from app.api.memory_api import list_all_memories, memory_stats

payload = {
    "query": "Explain Ohm's law simply",
    "user_id": "test_user"
}

response = ask_question(payload)

print("\nRESPONSE:")
print(response)

print("\nMEMORIES:")
print(list_all_memories())

print("\nSTATS:")
print(memory_stats())