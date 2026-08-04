from aiogram.types import User as TgUser
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.users import UserRepository


class UserService:
    def __init__(self, session: AsyncSession, admin_ids: set[int]) -> None:
        self.repo = UserRepository(session)
        self.admin_ids = admin_ids

    async def register(self, tg_user: TgUser):
        return await self.repo.get_or_create(
            telegram_id=tg_user.id,
            username=tg_user.username,
            full_name=tg_user.full_name,
            is_admin=tg_user.id in self.admin_ids,
        )
