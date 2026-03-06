from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from keyboards.keyboards import get_main_keyboard
from loguru import logger

router = Router()

@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    """Обработчик /start."""
    try:
        await message.answer_photo(photo="some_photo_id", caption="Добро пожаловать в Tokyo Store!", reply_markup=get_main_keyboard())
    except Exception as e:
        logger.error(f"Ошибка старта: {e}")