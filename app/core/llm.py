import os

MOCK_LLM = os.getenv("MOCK_LLM", "true") == "true"

class LLMEngine:
    def __init__(self):
        pass

    def generate(self, prompt: str, max_tokens: int = 256) -> str:
        if MOCK_LLM:
            return (
                "[MOCK LLM RESPONSE]\n\n"
                "This is what the LLM would see as context:\n\n"
                f"{prompt[:800]}"
            )

        # Real LLM will be plugged here later
        raise RuntimeError("Real LLM not enabled")
