import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties

from app.config import load_config
from app.handlers import start as h_start
from app.handlers import search as h_search

logging.basicConfig(level=logging.INFO)

async def main():
    cfg = load_config()
    if not cfg.bot_token:
        raise RuntimeError("BOT_TOKEN не задан в .env")

    bot = Bot(
        token=cfg.bot_token,
        default=DefaultBotProperties(parse_mode="HTML"),
    )
    dp = Dispatcher()

    dp.include_router(h_start.router)
    dp.include_router(h_search.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
