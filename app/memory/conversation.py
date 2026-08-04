from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.messages import MessageRepository


class ConversationMemory:
    def __init__(self, session: AsyncSession, max_messages: int = 12) -> None:
        self.repo = MessageRepository(session)
        self.max_messages = max_messages

    async def add(self, user_id: int, role: str, content: str) -> None:
        await self.repo.add(user_id, role, content[:8000])

    async def context(self, user_id: int) -> list[dict[str, str]]:
        messages = await self.repo.recent(user_id, self.max_messages)
        return [{'role': m.role, 'content': m.content} for m in messages]
