import os
from .ollama_client import OllamaClient
from .openai_client import OpenAIClient


def get_llm():

    provider = os.getenv("LLM_PROVIDER", "ollama")

    if provider == "ollama":
        return OllamaClient(
            model=os.getenv("OLLAMA_MODEL", "llama3:8b"),
            base_url=os.getenv("OLLAMA_URL", "http://localhost:11434"),
        )

    elif provider == "openai":
        return OpenAIClient(
            api_key=os.getenv("OPENAI_API_KEY"),
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        )

    else:
        raise ValueError("Unsupported LLM provider")
