from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession
from app.ai.factory import build_ai_provider
from app.config.settings import get_settings
from app.memory.conversation import ConversationMemory
from app.services.documents import DocumentService
from app.services.users import UserService

router = Router()
SYSTEM = 'You are Alex v2, a concise, helpful Telegram AI assistant. Use Telegram Markdown where useful.'


async def answer_ai(message: Message, session: AsyncSession, prompt: str) -> None:
    if not message.from_user:
        return
    user = await UserService(session, get_settings().admins).register(message.from_user)
    memory = ConversationMemory(session)
    await memory.add(user.id, 'user', prompt)
    provider = build_ai_provider(get_settings())
    chunks: list[str] = []
    sent = await message.answer('Thinking...')
    messages = [{'role': 'system', 'content': SYSTEM}, *await memory.context(user.id)]
    async for chunk in provider.stream_chat(messages):
        chunks.append(chunk)
        if len(''.join(chunks)) % 400 < len(chunk):
            await sent.edit_text(''.join(chunks)[:3900], parse_mode='Markdown')
    final = ''.join(chunks) or 'No response received.'
    await memory.add(user.id, 'assistant', final)
    await sent.edit_text(final[:3900], parse_mode='Markdown')


@router.message(Command('image'))
async def image(message: Message) -> None:
    prompt = (message.text or '').partition(' ')[2]
    provider = build_ai_provider(get_settings())
    await message.answer(await provider.generate_image(prompt or 'Telegram assistant illustration'))


@router.message(F.text)
async def chat(message: Message, session: AsyncSession) -> None:
    await answer_ai(message, session, message.text or '')


@router.message(F.document)
async def document(message: Message, session: AsyncSession) -> None:
    bot = message.bot
    doc = message.document
    if not doc:
        return
    file = await bot.get_file(doc.file_id)
    data = await bot.download_file(file.file_path or '')
    raw = data.read()
    text = DocumentService.read_pdf(raw) if doc.file_name and doc.file_name.endswith('.pdf') else DocumentService.read_text(raw)
    await answer_ai(message, session, f'Please summarize this document:\n{text}')


@router.message(F.voice)
async def voice(message: Message) -> None:
    await message.answer('Voice transcription pipeline is available; connect a free transcription backend before production use.')
