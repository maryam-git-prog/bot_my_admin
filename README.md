


# 🤖 Telegram & Instagram Service Sales Bot

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Django](https://img.shields.io/badge/framework-Django-green.svg)
![PostgreSQL](https://img.shields.io/badge/database-PostgreSQL-blue.svg)
![Aiogram](https://img.shields.io/badge/library-Aiogram-orange.svg)

یک ربات پیشرفته و خودکار جهت مدیریت فروش خدمات در پلتفرم‌های تلگرام و اینستاگرام. این سیستم به گونه‌ای طراحی شده است که تمامی فرآیندهای مدیریتی (از تغییر قیمت تا مدیریت کارت‌ها و تحلیل آمار) بدون نیاز به دسترسی به کد یا سرور و مستقیماً از طریق رابط کاربری ربات یا پنل مدیریت انجام شود.

## 🌟 ویژگی‌های کلیدی (Key Features)

### 🛒 بخش مشتری (User Interface)
*   **خرید هوشمند:** مشاهده لیست خدمات، انتخاب سرویس و فرآیند خرید گام‌به‌گام.
*   **پرداخت کارت‌به‌کارت:** امکان ارسال تصویر رسید پس از واریز وجه جهت تایید ادمین.
*   **تجربه کاربری روان:** استفاده از ماشین وضعیت (FSM) برای جلوگیری از سردرگمی کاربر در مسیر خرید.

### 🛠 پنل مدیریت ادمین (Admin Dashboard)
*   **مدیریت دینامیک محتوا:** امکان تغییر متن خوش‌آمدگویی (`welcome_msg`) و شماره کارت‌های بانکی در لحظه.
*   **مدیریت ادمین‌ها:** قابلیت افزودن یا حذف ادمین‌های جدید از طریق ربات با فرمت ID (جدا شده با کاما).
*   **مدیریت کانال‌های هدف:** قابلیت مدیریت لیست کانال‌ها (`target_channels`) جهت ارسال پیام‌های تبلیغاتی.
*   **ارسال پیام دسته جمعی (Broadcast):** ارسال پیام‌های اطلاع‌رسانی یا تبلیغاتی به تمامی کاربران ربات و کانال‌های متصل به صورت یکپارچه.

### 📊 تحلیل و گزارش‌دهی (Analytics)
*   **گزارش روزانه:** مشاهده آمار لحظه‌ای شامل:
    *   تعداد سفارش‌های موفق.
    *   تعداد کاربران جدید.
    *   مجموع درآمد حاصل از فروش در روز جاری.

## 🏗 ساختار پروژه (Project Architecture)

پروژه با ساختاری ماژولار و تفکیک شده طراحی شده است تا قابلیت توسعه (Scalability) و نگهداری (Maintainability) بالایی داشته باشد:

```text
project/
├── bot/                    # هسته اصلی ربات (Aiogram Handlers)
│   ├── handlers/           # مدیریت دستورات کاربر و ادمین
│   ├── db_utils.py         # عملیات‌های ناهمگام (Async) با دیتابیس
│   ├── states.py          # مدیریت وضعیت‌های کاربر (FSM)
│   └── main.py             # نقطه ورود اصلی ربات
├── shop/                   # هسته‌ی مدیریتی و دیتابیس (Django)
│   ├── models.py           # مدل‌های کاربر، سفارش، سرویس و تنظیمات سیستم
│   ├── admin_dashboard.py  # موتور محاسبات آماری
│   └── signals.py          # اجرای خودکار عملیات (مانند تایید سفارش)
├── mybot/                  # تنظیمات اصلی پروژه و تنظیمات جنگو
├── .env                    # متغیرهای محیطی و اطلاعات حساس
└── requirements.txt       # پیش‌نیازهای پروژه
```

## 🚀 تکنولوژی‌های استفاده شده (Tech Stack)

*   **Language:** Python 3.9+
*   **Bot Framework:** Aiogram (Asynchronous)
*   **Backend/Admin Panel:** Django
*   **Database:** PostgreSQL
*   **Environment Management:** Dotenv

## ⚙️ راه اندازی (Installation & Setup)

۱. ابتدا مخزن را کلون کنید:
```bash
git clone https://github.com/maryam_git_prog/bot_my_dmin.git
cd bot_my_admin
```

۲. محیط مجازی ایجاد و فعال کنید:
```bash
python -m venv venv
source venv/bin/activate  # در ویندوز: venv\Scripts\activate
```

۳. پیش‌نیازها را نصب کنید:
```bash
pip install -r requirements.txt
```

۴. فایل `.env` را بر اساس نمونه ایجاد و تنظیمات خود (Token Bot، Database URL و ...) را در آن وارد کنید.

۵. اجرای پروژه:
```bash
python bot/main.py
```

## 📝 ملاحظات امنیتی
*   تمام اطلاعات حساس مانند توکن‌ها و رمزهای عبور در فایل `.env` قرار گرفته و هرگز در مخزن عمومی منتشر نمی‌شوند.
*   دسترسی به دستورات ادمین تنها برای `admin_ids` تعریف شده در دیتابیس امکان‌پذیر است.

---
**Developed with ❤️ for High-Performance Sales Automation**
```

***

