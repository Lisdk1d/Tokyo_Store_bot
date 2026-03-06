# filepath: tokyo_store/utils/utils.py
from typing import Dict, List, Optional
from aiogram import Bot
from aiogram.types import FSInputFile
from loguru import logger

async def send_products(bot: Bot, chat_id: int, message_id: int, category: str, products_dict: Dict[str, List[Dict[str, Optional[str]]]]) -> None:
    """
    Отправляет список товаров.
    :param bot: Bot instance.
    :param chat_id: Chat ID.
    :param message_id: Message ID для edit.
    :param category: Категория.
    :param products_dict: Dict продуктов.
    """
    try:
        items = products_dict.get(category, [])
        if not items:
            await bot.edit_message_text("Нет товаров в категории.", chat_id, message_id)
            return
        text = f"Товары в {category}:\n"
        for i, item in enumerate(items, 1):
            text += f"{i}. {item['desc']} - {item['price']} руб.\n"
        if items[0]['file_id']:  # Пример с первым фото
            await bot.edit_message_media(media=FSInputFile(item['file_id']), chat_id=chat_id, message_id=message_id)
        await bot.edit_message_text(text, chat_id, message_id)
    except Exception as e:
        logger.error(f"Ошибка отправки: {e}")

def filter_products(products: Dict[str, List[Dict[str, Optional[str]]]], category: str, sort: Optional[str] = None) -> List[Dict[str, Optional[str]]]:
    """
    Фильтрует продукты.
    :param products: Dict продуктов.
    :param category: Категория.
    :param sort: Сортировка.
    :return: List товаров.
    """
    items = products.get(category, [])
    if sort == 'price_asc':
        return sorted(items, key=lambda x: int(x['price']))
    elif sort == 'price_desc':
        return sorted(items, key=lambda x: int(x['price']), reverse=True)
    return items