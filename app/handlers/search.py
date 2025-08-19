# app/handlers/search.py
from aiogram import Router, F
from aiogram.filters import StateFilter
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from app.keyboards.cities import CITIES
from app.keyboards.common import confirm_keyboard
from app.states import SearchFlow            # <<< вот эта строка нужна
from app.utils.texts import ASK_QUERY, CONFIRM, PROCESSING, DONE, CANCELLED
from app.services.cian_client import fetch_ads
from app.services.excel import build_excel
from io import BytesIO

...
router = Router()

@router.callback_query(StateFilter(SearchFlow.city), F.data.startswith("city_"))
async def choose_city(cb: CallbackQuery, state: FSMContext):
    code = cb.data.removeprefix("city_")
    await state.update_data(city_code=code, city_label=CITY_MAP.get(code, code))
    await cb.message.answer(ASK_QUERY)
    await cb.answer()
    await state.set_state(SearchFlow.query)

@router.message(StateFilter(SearchFlow.query))
async def get_query(msg: Message, state: FSMContext):
    q = (msg.text or "").strip()
    await state.update_data(query=q)
    kb = confirm_keyboard()
    await msg.answer(CONFIRM, reply_markup=kb.as_markup())
    await state.set_state(SearchFlow.confirm)

@router.callback_query(StateFilter(SearchFlow.confirm), F.data == "confirm_no")
async def cancel(cb: CallbackQuery, state: FSMContext):
    await state.clear()
    await cb.message.answer(CANCELLED)
    await cb.answer()

@router.callback_query(StateFilter(SearchFlow.confirm), F.data == "confirm_yes")
async def make_excel(cb: CallbackQuery, state: FSMContext):
    ...
