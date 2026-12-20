# bot/handlers/order.py
from aiogram import Router, F
from aiogram.types import Message,InlineKeyboardMarkup,InlineKeyboardButton,CallbackQuery
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext
from bot.states import OrderState
from bot.db_utils import get_active_services, get_service_by_id ,get_system_setting

router = Router()



@router.message(F.text == "🛒 خرید سرویس")
async def choose_service(message: Message, state: FSMContext):
    # ۱. دریافت لیست سرویس‌های فعال از دیتابیس
    services = await get_active_services()
    
    if not services:
        await message.answer("در حال حاضر هیچ سرویسی موجود نیست. لطفاً بعداً تلاش کنید.")
        return

    # ۲. ساخت دکمه‌های شیشه‌ای (Inline Keyboard) برای هر سرویس
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])
    
    for service in services:
        # ساخت دکمه: نام سرویس به عنوان متن، و ID سرویس به عنوان callback_data
        button = InlineKeyboardButton(
            text=f"{service.name} - {service.price} ریال", 
            callback_data=f"select_service_{service.id}"
        )
        keyboard.inline_keyboard.append([button])

    await message.answer("لطفاً سرویس مورد نظر خود را انتخاب کنید:", reply_markup=keyboard)
    await state.set_state(OrderState.waiting_for_service)

# ۳. مدیریت کلیک روی دکمه سرویس‌ها

@router.callback_query(F.data.startswith("select_service_"))
async def service_selected_callback(callback: CallbackQuery, state: FSMContext):
    # ۱. استخراج ID سرویس از callback_data
    service_id = int(callback.data.split("_")[2])
    
    # ۲. واکشی اطلاعات سرویس از دیتابیس برای پیدا کردن نام آن
    service = await get_service_by_id(service_id)
    
    if not service:
        await callback.answer("خطا در پیدا کردن سرویس!", show_alert=True)
        return

    # ۳. ذخیره ID سرویس در حافظه موقت (FSM)
    await state.update_data(
        service_id=service_id,
        amount=int(service.price)
    )
    
    await callback.answer() 
    
    # ۴. نمایش پیام حاوی نام سرویس انتخاب شده
    await callback.message.edit_text(
        f"✅ سرویس **{service.name}** انتخاب شد.\n"
        f"💰 مبلغ قابل واریز: {service.price} ریال\n\n"
        f"لطفاً عکس رسید واریزی را بفرستید."
    )
    
    # تغییر وضعیت به حالت دریافت رسید
    await state.set_state(OrderState.waiting_for_receipt) 

        # ۱. خواندن شماره کارت از تنظیمات سیستم (کلید پیش‌فرض را مثلاً card_number می‌گذاریم)
    card_number = await get_system_setting("card_number", "شماره کارتی ثبت نشده است")
    
    # ۲. نمایش پیام حاوی نام سرویس، مبلغ و شماره کارت
    await callback.message.edit_text(
        f"✅ سرویس **{service.name}** انتخاب شد.\n"
        f"💰 مبلغ قابل واریز: {service.price} ریال\n\n"
        f"💳 **شماره کارت برای واریز:**\n`{card_number}`\n\n"
        f"لطفاً پس از واریز، عکس رسید خود را بفرستید."
    )
    
    # تغییر وضعیت به حالت دریافت رسید
    await state.set_state(OrderState.waiting_for_receipt)   


