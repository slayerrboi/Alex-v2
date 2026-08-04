from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message as TgMessage
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.settings import get_settings
from app.models import Message, User

router = Router()


@router.message(Command("stats"))
async def stats(message: TgMessage, session: AsyncSession) -> None:
    if not message.from_user or message.from_user.id not in get_settings().admin_id_set:
        await message.answer("Admin only.")
        return
    users = await session.scalar(select(func.count(User.id)))
    messages = await session.scalar(select(func.count(Message.id)))
    await message.answer(f"Users: {users or 0}\nMessages: {messages or 0}")
