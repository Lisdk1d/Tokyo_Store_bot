from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.keyboards import get_main_keyboard
from loguru import logger

router = Router()

@router.callback_query(F.data == "manager")
async def manager_handler(query: CallbackQuery) -> None:
    """Связь с менеджером."""
    try:
        await query.message.edit_text("Свяжитесь с менеджером: @manager_username", reply_markup=get_main_keyboard())
    except Exception as e:
        logger.error(f"Ошибка менеджера: {e}")