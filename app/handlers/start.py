# app/handlers/start.py
from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart  # добавим
from app.keyboards.cities import cities_keyboard
from app.states import SearchFlow
from app.utils.texts import WELCOME, ASK_CITY

router = Router()

@router.message(CommandStart())   # было F.text == "/start"
async def cmd_start(msg: Message, state: FSMContext):
    await state.clear()
    await msg.answer(WELCOME)
    kb = cities_keyboard()
    await msg.answer(ASK_CITY, reply_markup=kb.as_markup())
    await state.set_state(SearchFlow.city)
