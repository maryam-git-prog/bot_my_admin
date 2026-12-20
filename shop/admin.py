from django.contrib import admin
from django.utils.html import format_html
from .models import User, Service, Order, SystemSetting

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('telegram_id', 'first_name', 'username', 'is_admin', 'joined_at')
    list_filter = ('is_admin',)
    search_fields = ('telegram_id', 'first_name')

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'is_active')
    list_editable = ('is_active', 'price')
    list_filter = ('is_active', 'category')
    search_fields = ('name',)

@admin.register(SystemSetting)
class SystemSettingAdmin(admin.ModelAdmin):
    list_display = ('key', 'value')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # ۱. نمایش در لیست اصلی
    list_display = ('id', 'user', 'service', 'amount', 'status', 'display_receipt_inline', 'created_at')
    list_filter = ('status', 'created_at', 'service')
    search_fields = ('user__first_name', 'user__telegram_id', 'user__username')
    readonly_fields = ('created_at', 'updated_at', 'display_receipt_large') # حتما display_receipt_large را اینجا اضافه کن
    actions = ['make_completed', 'make_rejected']

    # ۲. تنظیمات صفحه جزئیات (وقتی روی یک سفارش کلیک می‌کنی)
    fieldsets = (
        (None, {
            'fields': ('user', 'service', 'amount', 'status', 'receipt_photo', 'display_receipt_large')
        }),
        ('زمان‌ها', {
            'fields': ('created_at', 'updated_at'),
        }),
    )

    # ۳. پیش‌نمایش کوچک در لیست اصلی
    def display_receipt_inline(self, obj):
        if obj.receipt_photo:
            return format_html('<img src="{}" style="width: 50px; height: auto;" />', obj.receipt_photo.url)
        return "بدون عکس"
    display_receipt_inline.short_description = 'پیش‌نمایش'

    # ۴. نمایش عکس بزرگ در صفحه جزئیات
    def display_receipt_large(self, obj):
        if obj.receipt_photo:
            return format_html('<img src="{}" style="width: 400px; height: auto; border: 2px solid #ddd; padding: 5px;" />', obj.receipt_photo.url)
        return "عکس یافت نشد"
    display_receipt_large.short_description = 'تصویر بزرگ رسید'

    # اکشن‌ها
    @admin.action(description='تایید سفارش‌ها (✅)')
    def make_completed(self, request, queryset):
        updated = queryset.update(status='completed')
        self.message_user(request, f"{updated} سفارش تایید شد.")

    @admin.action(description='رد سفارش‌ها (❌)')
    def make_rejected(self, request, queryset):
        updated = queryset.update(status='rejected')
        self.message_user(request, f"{updated} سفارش رد شد.")














