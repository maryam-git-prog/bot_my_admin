from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from asgiref.sync import sync_to_async

# وارد کردن تابع دیتابیس که قبلاً نوشتیم
from bot.db_utils import get_target_channels_async, get_admin_ids_sync
from shop.models import User

router = Router()

@router.message(Command("broadcast"))
async def broadcast_to_channels_handler(message: Message):
    # ۱. بررسی دسترسی ادمین
    user_record = await sync_to_async(User.objects.filter(telegram_id=message.from_user.id, is_admin=True).first)()
    
    if not user_record:
        await message.answer("❌ شما دسترسی ادمین ندارید.")
        return

    # ۲. دریافت متن پیام از ادمین
    # ادمین باید پیام را به صورت: /broadcast متن پیام شما
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("⚠️ لطفا متن پیام را وارد کنید.\n\nمثال:\n`/broadcast سلام به همه کاربران`", parse_mode="Markdown")
        return

    broadcast_text = args[1]
    
    # ۳. دریافت لیست کانال‌ها از دیتابیس
    channels = await get_target_channels_async()

    if not channels:
        await message.answer("ℹ️ هیچ کانالی در تنظیمات یافت نشد. ابتدا آی‌دی کانال‌ها را در SystemSetting وارد کنید.")
        return

    await message.answer(f"🚀 شروع ارسال پیام به {len(channels)} کانال...")

    success_count = 0
    fail_count = 0

    # ۴. حلقه ارسال پیام
    for chat_id in channels:
        try:
            await message.bot.send_message(chat_id=chat_id, text=broadcast_text)
            success_count += 1
        except Exception as e:
            print(f"Failed to send to {chat_id}: {e}")
            fail_count += 1

    # ۵. گزارش نهایی به ادمین
    await message.answer(
        f"✅ **عملیات ارسال به پایان رسید:**\n\n"
        f"✔️ موفق: `{success_count}`\n"
        f"❌ خطا: `{fail_count}`",
        parse_mode="Markdown"
    )
