import os
import asyncio
import django
import logging
from django.db import router
from dotenv import load_dotenv

# ۱. بارگذاری متغیرهای محیطی
load_dotenv()
os.environ.setdefault('DJANGO_SETTINGS_MODULE','mybot.settings')

# ۲. راه اندازی جنگو (باید قبل از ایمپورت مدل‌ها یا روترها باشد)
django.setup()

# ۳. تنظیمات لاگ
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# ۴. ایمپورت کردن ابزارهای اصلی تلگرام
from aiogram import Bot, Dispatcher

# ۵. ایمپورت کردن روترها (فقط یک بار!)
# نکته: دقت کنید نام فایل‌ها دقیقاً با آنچه در پوشه handlers هست یکی باشد
from bot.handlers import start, order, receipt_handlers, admin_stats, admin_broadcast



# ۶. تنظیمات اولیه ربات
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN در فایل .env پیدا نشد!")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ۷. ثبت روترها در Dispatcher (فقط یک بار برای هر روتر)
dp.include_router(start.router)
dp.include_router(order.router)
dp.include_router(receipt_handlers.router)
dp.include_router(admin_broadcast.router)
dp.include_router(admin_stats.router)

# ۸. تابع اصلی برای اجرای ربات
async def main():
    logging.info("Bot is starting...")
    try:
        # skip_updates=True باعث می‌شود پیام‌های قدیمی که در زمان آفلاین بودن ربات ارسال شده‌اند، نادیده گرفته شوند
        await dp.start_polling(bot, skip_updates=True)
    except Exception as e:
        logging.error(f"Critical error in main loop: {e}")
    finally:
        await bot.session.close()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Bot stopped by user.")
