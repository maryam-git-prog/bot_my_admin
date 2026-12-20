# db_utils.py
from asgiref.sync import sync_to_async
from shop.models import User, Service, Order,SystemSetting

async def get_system_setting(setting_key, default_value):
    """
    این تابع مقدار یک تنظیم را از دیتابیس می‌خواند.
    اگر پیدا نشد، مقدار پیش‌فرض (default_value) را برمی‌گرداند.
    """
    try:
        # استفاده از aget برای سازگاری با برنامه‌نویسی Async
        setting = await SystemSetting.objects.aget(key=setting_key)
        return setting.value
    except SystemSetting.DoesNotExist:
        return default_value

@sync_to_async
def get_admin_ids_sync():
    """
    این تابع داخل یک ترد جداگانه (Sync) اجرا می‌شود 
    تا با محیط Async ربات تداخل ایجاد نکند.
    """
    try:
        # پیدا کردن تنظیمات با کلید admin_ids
        setting = SystemSetting.objects.get(key="admin_ids")
        ids_string = setting.value
        
        if not ids_string:
            return []
            
        # تبدیل رشته "123,456" به لیست [123, 456]
        return [int(i.strip()) for i in ids_string.split(",") if i.strip().isdigit()]
    except SystemSetting.DoesNotExist:
        return []
    except Exception as e:
        print(f"Error fetching admin_ids: {e}")
        return []
# حالا برای استفاده در هندلرها، یک نسخه async ارائه می‌دهیم:
async def get_admin_ids():
    return await get_admin_ids_sync()


@sync_to_async
def get_or_create_user(telegram_id, first_name, username=None):
    user, created = User.objects.get_or_create(
        telegram_id=telegram_id,
        defaults= {'first_name': first_name, 'username': username}
    )
    return user, created

@sync_to_async
def get_active_services():
    return list(Service.objects.filter(is_active=True))

@sync_to_async
def get_service_by_id(service_id):
    try:
        return Service.objects.get(id=service_id)
    except Service.DoesNotExist:
        return None

@sync_to_async
def create_order(user_id, service_id, amount, receipt_photo=None, first_name=None, username=None):
    """
    این تابع ابتدا کاربر را اطمینان حاصل می‌کند که وجود دارد، 
    سپس سفارش را ایجاد می‌کند تا از خطای ForeignKey جلوگیری شود.
    """
    # ۱. ابتدا کاربر را پیدا کن یا بساز (بسیار مهم برای جلوگیری از خطای IntegrityError)
    user, created = User.objects.get_or_create(
        telegram_id=user_id,
        defaults={'first_name': first_name or "Unknown", 'username': username}
    )
    
    # ۲. حالا که مطمئن هستیم کاربر وجود دارد، سفارش را می‌سازیم
    order = Order.objects.create(
        user=user,               # استفاده از خودِ شیء user به جای user_id
        service_id=service_id, 
        amount=amount,
        receipt_photo=receipt_photo # ذخیره آیدی عکس رسید
    )
    return order


@sync_to_async
def get_target_channels():
    """
    این تابع لیست آی‌دی کانال‌هایی که در SystemSetting ذخیره شده‌اند را می‌خواند.
    مثال ورودی در دیتابیس: "-100123, -100456"
    خروجی: [-100123, -100456]
    """
    try:
        setting = SystemSetting.objects.get(key="target_channels")
        channels_string = setting.value
        
        if not channels_string:
            return []
            
        # جدا کردن با کاما، حذف فاصله‌های خالی و تبدیل به عدد (int)
        return [int(c.strip()) for c in channels_string.split(",") if c.strip().lstrip('-').isdigit()]
    except SystemSetting.DoesNotExist:
        return []
    except Exception as e:
        print(f"Error fetching target_channels: {e}")
        return []

# نسخه Async برای استفاده راحت‌تر در هندلرها
async def get_target_channels_async():
    return await get_target_channels()









