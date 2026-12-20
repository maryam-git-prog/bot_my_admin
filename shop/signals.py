# shop/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from aiogram import Bot
from .models import Order
import asyncio
import os
import django

# برای اینکه بتوانیم از داخل Django کدهای Async ربات را اجرا کنیم
def run_async_task(coro):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    return loop.run_until_complete(coro)

@receiver(post_save, sender=Order)
def order_status_changed(sender, instance, created, **kwargs):
    # اگر سفارش جدید ساخته شده (created=True) یا وضعیت آن تغییر کرده باشد
    # در اینجا تمرکز روی تغییر وضعیت است
    
    # ما فقط می‌خواهیم وقتی وضعیت از PENDING به چیز دیگری تغییر کرد پیام بفرستیم
    # برای سادگی در این مرحله، هر بار که ذخیره شد پیام می‌فرستیم (با چک کردن وضعیت)
    
    # وارد کردن ماژول ربات برای ارسال پیام
    # نکته: باید مسیر bot.main را بر اساس ساختار خودت تنظیم کنی
    

    async def send_telegram_notification():
        if instance.status == 'completed':
            text = f"✅ سفارش شماره {instance.id} شما با موفقیت تایید شد!\nمبلغ: {instance.amount} ریال"
        elif instance.status == 'rejected':
            text = f"❌ متاسفانه سفارش شماره {instance.id} شما رد شد."
        else:
            return # اگر وضعیت تغییر نکرده بود

        try:
            await Bot.send_message(chat_id=instance.user.telegram_id, text=text)
        except Exception as e:
            print(f"Error sending telegram message: {e}")

    # اجرای تابع async در محیط sync جنگو
    run_async_task(send_telegram_notification())