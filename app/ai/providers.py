from abc import ABC, abstractmethod
from collections.abc import AsyncIterator


class AIProvider(ABC):
    @abstractmethod
    async def stream_chat(self, messages: list[dict[str, str]]) -> AsyncIterator[str]:
        raise NotImplementedError

    @abstractmethod
    async def transcribe_voice(self, data: bytes, filename: str) -> str:
        raise NotImplementedError

    @abstractmethod
    async def generate_image(self, prompt: str) -> str:
        raise NotImplementedError
