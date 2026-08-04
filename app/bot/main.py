import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from app.config.settings import get_settings
from app.handlers import chat, commands
from app.middlewares.database import DatabaseMiddleware
from app.middlewares.rate_limit import RateLimitMiddleware
from app.models import Base
from app.database.session import engine
from app.utils.logging import configure_logging


async def create_schema_for_sqlite() -> None:
    if engine.url.get_backend_name().startswith('sqlite'):
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)


async def main() -> None:
    settings = get_settings()
    configure_logging(settings.log_level)
    await create_schema_for_sqlite()
    bot = Bot(settings.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
    dp = Dispatcher()
    dp.update.middleware(DatabaseMiddleware())
    dp.message.middleware(RateLimitMiddleware(settings.rate_limit_messages, settings.rate_limit_window_seconds))
    dp.include_router(commands.router)
    dp.include_router(chat.router)
    logging.getLogger(__name__).info('Alex v2 started')
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
