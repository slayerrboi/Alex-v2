from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_telegram_id(self, telegram_id: int) -> User | None:
        return await self.session.scalar(select(User).where(User.telegram_id == telegram_id))

    async def get_or_create(self, telegram_id: int, username: str | None, full_name: str | None, is_admin: bool) -> User:
        user = await self.get_by_telegram_id(telegram_id)
        if user:
            user.username = username
            user.full_name = full_name
            user.is_admin = is_admin
            return user
        user = User(telegram_id=telegram_id, username=username, full_name=full_name, is_admin=is_admin)
        self.session.add(user)
        await self.session.flush()
        return user
