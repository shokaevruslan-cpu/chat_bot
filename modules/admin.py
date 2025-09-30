from telegram import ReplyKeyboardMarkup
from utils.database import fetch_alert_users, fetch_all_users, fetch_user_dialog

async def handle(update, context, main_menu):
    text = update.message.text or ""
    user_id = update.message.from_user.id

    if text == "Админ панель":
        context.user_data["section"] = "admin"
        context.user_data.pop("target_user", None)
        await update.message.reply_text(
            "Админ-панель:",
            reply_markup=ReplyKeyboardMarkup(
                [["⚡ Риски", "📋 Все пользователи"], ["Назад"]],
                resize_keyboard=True
            )
        )
    elif text == "⚡ Риски":
        users = fetch_alert_users()
        if not users:
            await update.message.reply_text("⚡ Рисков не найдено.", reply_markup=main_menu)
            return
        buttons = [[f"👤 {u}"] for u in users]
        await update.message.reply_text(
            "Пользователи с рисками:",
            reply_markup=ReplyKeyboardMarkup(buttons + [["Назад"]], resize_keyboard=True)
        )
    elif text == "📋 Все пользователи":
        users = fetch_all_users()
        if not users:
            await update.message.reply_text("Нет зарегистрированных пользователей.", reply_markup=main_menu)
            return
        buttons = [[f"👤 {u}"] for u in users]
        await update.message.reply_text(
            "Все пользователи:",
            reply_markup=ReplyKeyboardMarkup(buttons + [["Назад"]], resize_keyboard=True)
        )
    elif text.startswith("👤"):
        parts = text.split()
        if len(parts) > 1 and parts[1].isdigit():
            target_id = int(parts[1])
            context.user_data["target_user"] = target_id
            dialog = fetch_user_dialog(target_id)
            messages = "\n".join([f"{m[0]}: {m[1]}" for m in dialog]) if dialog else "Диалог пуст."
            await update.message.reply_text(
                f"Диалог с пользователем {target_id}:\n\n{messages}\n\n"
                "Теперь вы можете написать сообщение, и бот перешлёт его этому пользователю.",
                reply_markup=ReplyKeyboardMarkup([["Назад"]], resize_keyboard=True)
            )
    elif context.user_data.get("target_user"):
        target = context.user_data["target_user"]
        await context.bot.send_message(chat_id=target, text=text)
        await update.message.reply_text(f"✅ Сообщение отправлено пользователю {target}")
    elif text == "Назад":
        context.user_data["section"] = "menu"
        context.user_data.pop("target_user", None)
        await update.message.reply_text("Главное меню:", reply_markup=main_menu)
