from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.config.settings import get_settings
from app.models import Message as DbMessage, User
from app.services.users import UserService

router = Router()


@router.message(Command('start'))
async def start(message: Message, session: AsyncSession) -> None:
    if not message.from_user:
        return
    user = await UserService(session, get_settings().admins).register(message.from_user)
    await message.answer(f'Hello, {user.full_name or "there"}! I am Alex v2. Send me text, PDFs, documents, or voice notes.')


@router.message(Command('help'))
async def help_cmd(message: Message) -> None:
    await message.answer('/start - register\n/help - show help\n/stats - admin stats\n/image <prompt> - generate an image request')


@router.message(Command('stats'))
async def stats(message: Message, session: AsyncSession) -> None:
    if not message.from_user or message.from_user.id not in get_settings().admins:
        await message.answer('Admin only.')
        return
    users = await session.scalar(select(func.count(User.id)))
    messages = await session.scalar(select(func.count(DbMessage.id)))
    await message.answer(f'Users: {users}\nMessages: {messages}')
