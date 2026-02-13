# app/llm/ollama_client.py
# import asyncio
# class OllamaClient:
#     def __init__(self, model: str = "llama3:8b"):
#         self.model = model
#     async def generate(
#         self,
#         prompt: str,
#         temperature: float = 0.7,
#         system: Optional[str] = None,
#     ) -> str:
#         payload = {
#             "model": self.model,
#             "prompt": prompt,
#             "stream": False,
#             "options": {
#                 "temperature": temperature,
#             },
#         }
#         if system:
#             payload["system"] = system
#         async with httpx.AsyncClient(timeout=120) as client:
#             response = await client.post(OLLAMA_URL, json=payload)
#             response.raise_for_status()
#             data = response.json()
#         return data.get("response", "").strip()
#     async def chat(
#         self,
#         messages: list,
#         temperature: float = 0.7,
#         system: Optional[str] = None,
#     ) -> str:
#         payload = {
#             "model": self.model,
#             "messages": messages,
#             "stream": False,
#             "options": {
#                 "temperature": temperature,
#             },
#         }
#         if system:
#             payload["system"] = system
#         async with httpx.AsyncClient(timeout=120) as client:
#             response = await client.post(OLLAMA_CHAT_URL, json=payload)
#             response.raise_for_status()
#             data = response.json()
#             print("Ollama chat response:", data)

#         return data.get("message").get("content", "").strip()
    
import httpx
from .base import BaseLLM
from typing import Optional


class OllamaClient(BaseLLM):

    def __init__(self, model: str, base_url: str):
        self.model = model
        self.base_url = base_url

    async def generate(
        self,
        prompt: str,
        temperature: float = 0.7,
        system: Optional[str] = None,
    ) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
            },
        }

        if system:
            payload["system"] = system

        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(f"{self.base_url}/api/generate", json=payload)
            response.raise_for_status()
            data = response.json()

        return data.get("response", "").strip()

    async def chat(self, messages: list, temperature: float = 0.7) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": temperature},
        }

        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(
                f"{self.base_url}/api/chat",
                json=payload,
            )
            response.raise_for_status()
            data = response.json()

        message = data.get("message", {})
        return message.get("content", "").strip()
