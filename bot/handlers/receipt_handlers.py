import os
import traceback
from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from dotenv import load_dotenv

from bot.states import OrderState
from bot.db_utils import create_order,get_admin_ids

# بارگذاری فایل .env
load_dotenv()



router = Router()

@router.message(OrderState.waiting_for_receipt, F.photo)
async def handle_receipt(message: Message, state: FSMContext):
    data = await state.get_data()
    service_id = data.get("service_id")
    amount = data.get("amount", 0)
    
    if not service_id:
        await message.answer("❌ خطایی رخ داده است. لطفا دوباره از ابتدا سفارش خود را ثبت کنید.")
        await state.clear()
        return

    # دریافت آخرین و باکیفیت‌ترین عکس
    photo = message.photo[-1]
    photo_id = photo.file_id
    
    try:
        # --- بخش جدید: دانلود و ذخیره عکس در Media ---
        # ایجاد پوشه media/receipts اگر وجود نداشته باشد
        media_path = os.path.join(os.getcwd(), "media", "receipts")
        if not os.path.exists(media_path):
            os.makedirs(media_path)

        # دانلود فایل از تلگرام
        file_info = await message.bot.get_file(photo_id)
        file_name = f"receipt_{message.from_user.id}_{photo.file_unique_id}.jpg"
        destination = os.path.join(media_path, file_name)
        
        await message.bot.download_file(file_info.file_path, destination)
        # -------------------------------------------

        # حالا به جای photo_id، مسیر فایل ذخیره شده را به دیتابیس می‌دهیم
        # نکته: ما مسیر نسبی را ذخیره می‌کنیم تا با جنگو سازگار باشد
        relative_path = os.path.join("receipts", file_name)

        order = await create_order(
            user_id=message.from_user.id,
            service_id=service_id,
            amount=amount,
            receipt_photo=relative_path, # اینجا مسیر فایل ذخیره می‌شود
            first_name=message.from_user.first_name,
            username=message.from_user.username
        )

        if order:
            await state.clear()
            await message.answer("✅ رسید شما با موفقیت دریافت شد. پس از تایید ادمین، سرویس برای شما فعال می‌شود.")


            admins=await get_admin_ids()

            if not admins:
                 print("⚠️ هشدار: هیچ ادمینی در تنظیمات سیستم یافت نشد!")
            else:     
                for admin_id in admins:
                    try:
                        # برای ادمین از همان photo_id استفاده می‌کنیم تا سریع‌تر عکس را ببیند
                        await message.bot.send_photo(
                            chat_id=admin_id, 
                            photo=photo_id, 
                            caption=f"🔔 سفارش جدید!\nID: {order.id}\nمبلغ: {amount}"
                        )
                    except Exception as e:
                        print(f"Could not send message to admin {admin_id}: {e}")
        else:
             await message.answer("❌ متاسفانه مشکلی در ثبت سفارش پیش آمد. لطفا دوباره تلاش کنید.")

    except Exception as e:
        traceback.print_exc() 
        await message.answer("⚠️ بروز خطای سیستمی در پردازش رسید. لطفا دوباره تلاش کنید.")







