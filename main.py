# filepath: tokyo_store/main.py
import asyncio
from aiogram import Bot, Dispatcher
from config.config import settings
from handlers import start, assortment, manager, faq
from utils.parser import parse_channel
from loguru import logger

async def main() -> None:
    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()
    dp.include_routers(start.router, assortment.router, manager.router, faq.router)
    
    await parse_channel()
    
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Ошибка polling: {e}")

if __name__ == "__main__":
    asyncio.run(main())