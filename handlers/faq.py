from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.keyboards import get_main_keyboard
from loguru import logger

router = Router()

@router.callback_query(F.data == "faq")
async def faq_handler(query: CallbackQuery) -> None:
    """Показ FAQ."""
    try:
        text = "FAQ:\n1. Как купить? — Напишите менеджеру.\n2. Доставка? — По России."
        await query.message.edit_text(text, reply_markup=get_main_keyboard())
    except Exception as e:
        logger.error(f"Ошибка FAQ: {e}")