# shop/admin_dashboard.py
from django.contrib import admin
from django.db.models import Sum, Count
from django.utils.timezone import now
from datetime import timedelta
from .models import Order, User

# اینجا می‌توانیم متدهای محاسباتی آمار را قرار دهیم
class AnalyticsHelper:
    @staticmethod
    def get_summary_stats():
        today = now().date()
        
        # آمار کل
        total_users = User.objects.count()
        total_orders = Order.objects.count()
        
        # آمار امروز
        today_orders = Order.objects.filter(created_at__date=today)
        today_sales_count = today_orders.filter(status='completed').count()
        
        # مجموع درآمد تایید شده امروز
        today_revenue = today_orders.filter(status='completed').aggregate(
            total=Sum('amount')
        )['total'] or 0

        pending_orders = Order.objects.filter(status='pending').count()

        return {
            'total_users': total_users,
            'total_orders': total_orders,
            'today_sales_count': today_sales_count,
            'today_revenue': today_revenue,
            'pending_orders': pending_orders,
        }
