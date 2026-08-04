from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message as TgMessage
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.users import UserRepository

router = Router()


@router.message(Command("start"))
async def start(message: TgMessage, session: AsyncSession) -> None:
    user = message.from_user
    if user:
        await UserRepository(session).upsert(user.id, user.username, user.full_name)
    await message.answer(
        "👋 Hi, I’m *Alex v2*. Send text, PDFs, documents, or voice notes.", parse_mode="Markdown"
    )


@router.message(Command("help"))
async def help_command(message: TgMessage) -> None:
    await message.answer(
        "*Alex v2 commands*\n"
        "/start - register\n"
        "/help - help\n"
        "/stats - admin stats\n"
        "/image <prompt> - generate image artifact",
        parse_mode="Markdown",
    )
