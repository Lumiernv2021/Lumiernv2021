from aiogram.fsm.state import StatesGroup, State

class SearchFlow(StatesGroup):
    city = State()
    query = State()
    confirm = State()
