from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.keyboards import get_categories_keyboard, get_filters_keyboard
from utils.parser import products
from utils.utils import send_products, filter_products
from loguru import logger
from utils.parser import parse_channel

router = Router()

@router.callback_query(F.data == "assortment")
async def assortment_handler(query: CallbackQuery) -> None:
    """Показ ассортимента."""
    try:
        categories = list(products.keys())
        await query.message.edit_text("Выберите категорию:", reply_markup=get_categories_keyboard(categories))
    except Exception as e:
        logger.error(f"Ошибка ассортимента: {e}")

@router.callback_query(F.data.startswith("category:"))
async def category_handler(query: CallbackQuery) -> None:
    """Показ категории."""
    try:
        category = query.data.split(":")[1]
        items = filter_products(products, category)
        await send_products(query.bot, query.message.chat.id, query.message.message_id, category, {category: items})
        await query.message.edit_reply_markup(reply_markup=get_filters_keyboard(category))
    except Exception as e:
        logger.error(f"Ошибка категории: {e}")

@router.callback_query(F.data.startswith("filter:"))
async def filter_handler(query: CallbackQuery) -> None:
    """Обработка фильтров."""
    try:
        parts = query.data.split(":")
        category = parts[1]
        sort = parts[2]
        items = filter_products(products, category, sort)
        await send_products(query.bot, query.message.chat.id, query.message.message_id, category, {category: items})
    except Exception as e:
        logger.error(f"Ошибка фильтра: {e}")

@router.callback_query(F.data == "update")
async def update_handler(query: CallbackQuery) -> None:
    """Обновление кэша."""
    try:
        await parse_channel()
        await query.answer("Данные обновлены!")
    except Exception as e:
        logger.error(f"Ошибка обновления: {e}")

@router.callback_query(F.data == "back")
async def back_handler(query: CallbackQuery) -> None:
    """Назад в меню."""
    try:
        await query.message.edit_text("Главное меню:", reply_markup=get_main_keyboard())
    except Exception as e:
        logger.error(f"Ошибка назад: {e}")