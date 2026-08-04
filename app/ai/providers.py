from abc import ABC, abstractmethod
from collections.abc import AsyncIterator


class AIProvider(ABC):
    @abstractmethod
    async def stream_chat(self, messages: list[dict[str, str]]) -> AsyncIterator[str]:
        raise NotImplementedError

    @abstractmethod
    async def transcribe(self, file_bytes: bytes, filename: str) -> str:
        raise NotImplementedError

    @abstractmethod
    async def generate_image(self, prompt: str) -> bytes:
        raise NotImplementedError
