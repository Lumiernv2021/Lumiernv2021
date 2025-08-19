from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton

# Базовый список (можно расширять). В памяти у нас — Киселёвск и Прокопьевск.
CITIES = [
    ("Киселёвск", "KISELEVSK"),
    ("Прокопьевск", "PROKOPYEVSK"),
    ("Кемерово", "KEMEROVO"),
    ("Новокузнецк", "NOVOKUZNETSK"),
    ("Все города", "ALL"),
]

def cities_keyboard() -> InlineKeyboardBuilder:
    kb = InlineKeyboardBuilder()
    for title, code in CITIES:
        kb.button(text=title, callback_data=f"city_{code}")
    kb.adjust(2)  # по 2 кнопки в ряд
    return kb
