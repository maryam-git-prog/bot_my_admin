# bot/handlers/admin_stats.py
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

from asgiref.sync import sync_to_async
from django.utils.timezone import now
from django.db.models import Sum
from bot.db_utils import get_target_channels_async, get_admin_ids_sync
from shop.models import User

router = Router()

# تابع کمکی async برای گرفتن آمار از دیتابیس
@sync_to_async
def fetch_admin_stats():
    from shop.models import Order, User
    today = now().date()
    total_users = User.objects.count()
    pending_orders = Order.objects.filter(status='pending').count()
    completed_today = Order.objects.filter(created_at__date=today, status='completed').count()
    aggregation = Order.objects.filter(created_at__date=today, status='completed').aggregate(total=Sum('amount'))
    revenue_today = aggregation['total'] or 0
    
    return total_users, pending_orders, completed_today, revenue_today

@router.message(F.text == "/stats")
async def admin_stats_handler(message: Message):
    from shop.models import Order, User
    # چک کردن اینکه آیا کاربر ادمین است یا خیر (از مدل User)
    user_record = await sync_to_async(User.objects.filter(telegram_id=message.from_user.id, is_admin=True).first)()
    
    if not user_record:
        await message.answer("❌ شما دسترسی ادمین ندارید.")
        return

    # گرفتن آمار
    total_users, pending_orders, completed_today, revenue_today = await fetch_admin_stats()

    text = (
        f"📊 **آمار کلی ربات:**\n\n"
        f"👥 کل کاربران: `{total_users}`\n"
        f"⏳ سفارش‌های در انتظار تایید: `{pending_orders}`\n"
        f"✅ فروش موفق امروز: `{completed_today}`\n"
        f"💰 درآمد امروز: `{revenue_today:,}` ریال"
    )
    
    await message.answer(text, parse_mode="Markdown")

    
