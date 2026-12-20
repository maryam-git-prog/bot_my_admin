from aiogram import Router, types
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from bot.db_utils import get_system_setting

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    # ایجاد دکمه‌ای که در فایل order.py از آن استفاده کردید
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛒 خرید سرویس")]
        ],
        resize_keyboard=True
    )

    # ۲. خواندن متن خوش‌آمدگویی از دیتابیس
    # اگر در پنل ادمین چیزی برای 'welcome_msg' نساخته باشید، متن پیش‌فرض زیر نمایش داده می‌شود
    welcome_text = await get_system_setting(
        "welcome_msg", 
        "سلام! به ربات فروش خدمات خوش آمدید. 😊\nبرای مشاهده سرویس‌ها، از دکمه زیر استفاده کنید:"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=keyboard
    )
