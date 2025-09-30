from telegram import ReplyKeyboardMarkup

async def handle(update, context, main_menu):
    hotlines_text = (
        "☎️ Горячие линии помощи:\n\n"
        "📞 87081277302 — Консультант (военный психолог)\n   👤 Сарсенев Азамат Сабирович\n\n"
        "📞 87714776769 — Старший офицер (военный психолог)\n   👤 Мұханжар Азат Ағбайұлы\n"
    )
    back_menu = ReplyKeyboardMarkup([["Назад"]], resize_keyboard=True)
    await update.message.reply_text(hotlines_text, reply_markup=back_menu)
    try:
        await update.message.reply_photo(open("images/photo1.jpg", "rb"))
    except Exception as e:
        print(f"Фото не отправлено: {e}")

async def send_hotlines(update, context):
    await handle(update, context, None)
