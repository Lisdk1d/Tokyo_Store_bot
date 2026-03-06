import re
from typing import Dict, Optional, List
from telethon import TelegramClient
from telethon.sessions import StringSession
from loguru import logger

from config.config import settings

products: Dict[str, List[Dict[str, Optional[str]]]] = {}

async def parse_post(text: str) -> Optional[Dict[str, str]]:
    """
    Парсит текст поста.
    :param text: Текст поста.
    :return: Dict с данными или None.
    """
    try:
        category_match = re.search(r"Категория: (.+)", text)
        desc_match = re.search(r"Описание: (.+)", text)
        price_match = re.search(r"Цена: (\d+) руб.", text)
        if category_match and desc_match and price_match:
            return {
                'category': category_match.group(1).strip(),
                'desc': desc_match.group(1).strip(),
                'price': price_match.group(1).strip()
            }
        return None
    except Exception as e:
        logger.error(f"Ошибка парсинга: {e}")
        return None

async def parse_channel() -> None:
    """
    Парсит канал и обновляет products.
    """
    global products
    products.clear()
    try:
        async with TelegramClient(settings.telethon_session, settings.telethon_api_id, settings.telethon_api_hash) as client:
            async for message in client.iter_messages(settings.channel_username, limit=100):
                if message.text and message.photo:
                    data = await parse_post(message.text)
                    if data:
                        file_id = message.photo.file_id
                        cat = data['category']
                        if cat not in products:
                            products[cat] = []
                        products[cat].append({'desc': data['desc'], 'price': data['price'], 'file_id': file_id})
        logger.info("Кэш обновлен")
    except Exception as e:
        logger.error(f"Ошибка парсинга канала: {e}")