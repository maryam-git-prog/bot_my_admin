# bot/states.py
from aiogram.fsm.state import State, StatesGroup

class OrderState(StatesGroup):
    waiting_for_service = State()  # منتظر انتخاب سرویس توسط کاربر
    waiting_for_receipt = State()  # منتظر ارسال عکس رسید توسط کاربر
