from app.memory.vector_store import VectorStore

# Single shared store instance
_store = VectorStore()


def list_all_memories():
    """
    Returns all stored memory metadata.
    """
    return _store.get_all_memories()


def memories_by_user(user_id: str):
    """
    Returns memories belonging to a specific user.
    """
    return _store.get_memories_by_user(user_id)


def memory_stats():
    """
    Returns statistics about the vector store.
    """
    return _store.stats()
