from collections.abc import AsyncIterator

from app.ai.providers import AIProvider
from app.memory.conversation import ConversationMemory
from app.repositories.messages import MessageRepository


class AIService:
    def __init__(
        self, provider: AIProvider, memory: ConversationMemory, messages: MessageRepository
    ) -> None:
        self.provider = provider
        self.memory = memory
        self.messages = messages

    async def answer(self, user_id: int, prompt: str) -> AsyncIterator[str]:
        await self.messages.add(user_id, "user", prompt)
        chunks: list[str] = []
        async for chunk in self.provider.stream_chat(
            await self.memory.build_context(user_id, prompt)
        ):
            chunks.append(chunk)
            yield chunk
        await self.messages.add(user_id, "assistant", "".join(chunks))
