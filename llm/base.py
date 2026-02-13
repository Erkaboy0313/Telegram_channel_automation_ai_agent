from abc import ABC, abstractmethod


class BaseLLM(ABC):

    @abstractmethod
    async def chat(self, messages: list, temperature: float = 0.7) -> str:
        pass
