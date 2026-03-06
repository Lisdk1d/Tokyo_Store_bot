from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from typing import Dict, List, Optional

def get_main_keyboard() -> InlineKeyboardMarkup:
    """Генерирует главную клавиатуру."""
    buttons = [
        [InlineKeyboardButton(text="Ассортимент", callback_data="assortment")],
        [InlineKeyboardButton(text="FAQ", callback_data="faq")],
        [InlineKeyboardButton(text="Связь с менеджером", callback_data="manager")],
        [InlineKeyboardButton(text="Обновить данные", callback_data="update")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_categories_keyboard(categories: List[str]) -> InlineKeyboardMarkup:
    """Генерирует клавиатуру категорий."""
    buttons = [[InlineKeyboardButton(text=cat, callback_data=f"category:{cat}")] for cat in categories]
    buttons.append([InlineKeyboardButton(text="Назад", callback_data="back")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_filters_keyboard(category: Optional[str] = None) -> InlineKeyboardMarkup:
    """Генерирует клавиатуру фильтров."""
    prefix = f"filter:{category}:" if category else "filter:"
    buttons = [
        [InlineKeyboardButton(text="По цене ↑", callback_data=f"{prefix}price_asc")],
        [InlineKeyboardButton(text="По цене ↓", callback_data=f"{prefix}price_desc")],
        [InlineKeyboardButton(text="Назад", callback_data="back")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)