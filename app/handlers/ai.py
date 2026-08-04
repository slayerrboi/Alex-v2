from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import BufferedInputFile
from aiogram.types import Message as TgMessage
from sqlalchemy.ext.asyncio import AsyncSession

from app.ai.factory import build_ai_provider
from app.config.settings import get_settings
from app.memory.conversation import ConversationMemory
from app.repositories.messages import MessageRepository
from app.repositories.users import UserRepository
from app.services.ai_service import AIService
from app.services.documents import extract_text

router = Router()


async def _user_id(message: TgMessage, session: AsyncSession) -> int:
    tg = message.from_user
    if tg is None:
        raise RuntimeError("Telegram user is required")
    return (await UserRepository(session).upsert(tg.id, tg.username, tg.full_name)).id


async def _reply_stream(message: TgMessage, service: AIService, user_id: int, prompt: str) -> None:
    sent = await message.answer("Thinking…")
    text = ""
    async for chunk in service.answer(user_id, prompt):
        text += chunk
        if len(text) % 250 < len(chunk):
            await sent.edit_text(text[:4096], parse_mode="Markdown")
    await sent.edit_text(text[:4096] or "No response.", parse_mode="Markdown")


@router.message(Command("image"))
async def image(message: TgMessage) -> None:
    prompt = (message.text or "").removeprefix("/image").strip()
    if not prompt:
        await message.answer("Usage: /image <prompt>")
        return
    data = await build_ai_provider(get_settings()).generate_image(prompt)
    await message.answer_document(BufferedInputFile(data, filename="alex-image.svg"))


@router.message(F.document)
async def document(message: TgMessage, session: AsyncSession) -> None:
    assert message.bot and message.document
    file = await message.bot.get_file(message.document.file_id)
    buffer = await message.bot.download_file(file.file_path or "")
    data = buffer.read() if buffer else b""
    text = extract_text(message.document.file_name or "document.txt", data)
    await message.answer(
        f"Read {len(text)} characters. "
        "Ask me about it, or send a prompt with the document attached next time."
    )


@router.message(F.voice)
async def voice(message: TgMessage) -> None:
    assert message.bot and message.voice
    file = await message.bot.get_file(message.voice.file_id)
    buffer = await message.bot.download_file(file.file_path or "")
    data = buffer.read() if buffer else b""
    text = await build_ai_provider(get_settings()).transcribe(data, "voice.ogg")
    await message.answer(text)


@router.message(F.text)
async def text(message: TgMessage, session: AsyncSession) -> None:
    repo = MessageRepository(session)
    service = AIService(build_ai_provider(get_settings()), ConversationMemory(repo), repo)
    await _reply_stream(message, service, await _user_id(message, session), message.text or "")
