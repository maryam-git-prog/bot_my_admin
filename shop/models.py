from django.db import models
from django.utils import timezone
from django_jalali.db import models as jmodels

class OrderStatus(models.TextChoices):
    PENDING = 'pending', 'در انتظار تایید'
    COMPLETED = 'completed', 'تایید شده (موفق)'
    REJECTED = 'rejected', 'رد شده'

class User(models.Model):
    telegram_id = models.BigIntegerField(unique=True, verbose_name="شناسه تلگرام")
    username = models.CharField(max_length=255, null=True, blank=True, verbose_name="نام کاربری")
    first_name = models.CharField(max_length=255, verbose_name="نام")
    joined_at = jmodels.jDateTimeField(auto_now_add=True, verbose_name="تاریخ عضویت")
    is_admin = models.BooleanField(default=False, verbose_name="مدیر است؟")

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"

    def __str__(self):
        return f"{self.first_name} ({self.telegram_id})"

class Service(models.Model):
    name = models.CharField(max_length=255, verbose_name="نام خدمت")
    description = models.TextField(verbose_name="توضیحات")
    price = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="قیمت (ریال)")
    category = models.CharField(max_length=100, blank=True, verbose_name="دسته بندی")
    is_active = models.BooleanField(default=True, verbose_name="فعال بودن")

    class Meta:
        verbose_name = "خدمت"
        verbose_name_plural = "خدمات"

    def __str__(self):
        return self.name
    


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name="کاربر")
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name='orders', verbose_name="خدمت")
    amount = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="مبلغ سفارش")
    status = models.CharField(
        max_length=10, 
        choices=OrderStatus.choices, 
        default=OrderStatus.PENDING,
        verbose_name="وضعیت"
    )

    receipt_photo= models.ImageField(upload_to='receipts/', null=True, blank=True,verbose_name="عکس رسید")
        
        # این فیلد قدیمی را اگر می‌خواهید نگه دارید بماند، اما برای نمایش عکس در ادمین از فیلد بالا استفاده می‌کنیم
    #receipt_photo_id = models.CharField(max_length=255, null=True, blank=True, verbose_name="آیدی تلگرام (احتیاطی)")


    created_at = jmodels.jDateTimeField(auto_now_add=True, verbose_name="زمان ثبت")
    updated_at = jmodels.jDateTimeField(auto_now=True, verbose_name="آخرین تغییر")

    class Meta:
        verbose_name = "سفارش"
        verbose_name_plural = "سفارشات"

    def __str__(self):
        return f"سفارش {self.id} - {self.user.first_name}"

class SystemSetting(models.Model):
    key = models.CharField(max_length=100, unique=True, verbose_name="نام تنظیم")
    value = models.TextField(verbose_name="مقدار")

    class Meta:
        verbose_name = "تنظیمات"
        verbose_name_plural = "تنظیمات سیستم"

    def __str__(self):
        return self.key

