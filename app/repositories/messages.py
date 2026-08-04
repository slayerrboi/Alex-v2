from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.message import Message


class MessageRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add(self, user_id: int, role: str, content: str) -> Message:
        message = Message(user_id=user_id, role=role, content=content)
        self.session.add(message)
        await self.session.flush()
        return message

    async def recent(self, user_id: int, limit: int = 12) -> list[Message]:
        rows = await self.session.scalars(
            select(Message).where(Message.user_id == user_id).order_by(desc(Message.id)).limit(limit)
        )
        return list(reversed(rows.all()))
