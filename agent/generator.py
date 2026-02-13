from llm.ollama_client import OllamaClient
from llm.prompts import BASE_SYSTEM_PROMPT


class Generator:
    def __init__(self, client):
        self.client = client

    async def generate(self, plan: dict) -> str:
        return await self.client.generate(
            prompt=plan["prompt"],
            system=BASE_SYSTEM_PROMPT,
            temperature=0.7,
        )