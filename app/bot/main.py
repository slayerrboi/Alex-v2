import asyncio
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware, Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import TelegramObject

from app.config.settings import get_settings
from app.database.session import SessionLocal
from app.handlers import admin, ai, common
from app.middlewares.rate_limit import RateLimitMiddleware
from app.utils.logging import configure_logging


class DatabaseMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        async with SessionLocal() as session:
            data["session"] = session
            return await handler(event, data)


def build_dispatcher() -> Dispatcher:
    settings = get_settings()
    dp = Dispatcher()
    dp.update.middleware(DatabaseMiddleware())
    dp.message.middleware(
        RateLimitMiddleware(settings.rate_limit_messages, settings.rate_limit_window_seconds)
    )
    dp.include_routers(common.router, admin.router, ai.router)
    return dp


async def main() -> None:
    settings = get_settings()
    configure_logging(settings.log_level)
    bot = Bot(settings.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
    await build_dispatcher().start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
