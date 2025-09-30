from telegram import ReplyKeyboardMarkup
from utils.openrouter_client import chat_with_ai
from utils.database import save_ai_message, save_alert
from utils.suicide_detector import detect_risk
from config import ADMINS
import modules.hotlines as hotlines


async def handle(update, context, main_menu):
    text = update.message.text or ""
    user_id = update.message.from_user.id

    if text == "💬 Поддержка":
        context.user_data["mode"] = "chat_ai"
        context.user_data["section"] = "support"
        await update.message.reply_text(
            "Я здесь, чтобы поддержать тебя 💜 Напиши мне, как ты себя чувствуешь.\n\n"
            "Для выхода нажми «Назад».",
            reply_markup=ReplyKeyboardMarkup([["Назад"]], resize_keyboard=True)
        )

    elif text == "Назад":
        context.user_data["mode"] = None
        context.user_data["section"] = "menu"
        await update.message.reply_text("Главное меню", reply_markup=main_menu)

    elif context.user_data.get("mode") == "chat_ai":
        save_ai_message(user_id, "user", text)

        is_risk, excerpt, risk_type = detect_risk(text)
        if is_risk:
            save_alert(user_id, excerpt, risk_type)

            # Уведомление админов
            for admin_id in ADMINS:
                try:
                    await context.bot.send_message(
                        chat_id=admin_id,
                        text=f"🚨 [{risk_type.upper()}] у пользователя {user_id}\nСообщение: {excerpt}"
                    )
                except Exception as e:
                    print(f"Не удалось уведомить {admin_id}: {e}")

            # Горячая линия
            await hotlines.send_hotlines(update, context)

            # Ответ AI
            try:
                reply = await chat_with_ai(text)
            except Exception as e:
                print(f"Ошибка AI: {e}")
                reply = "Я слышу твою тревогу. Давай попробуем обсудить это подробнее."

            await update.message.reply_text(reply)
            save_ai_message(user_id, "assistant", reply)
            return

        # Если риска нет
        try:
            reply = await chat_with_ai(text)
        except Exception as e:
            print(f"Ошибка AI: {e}")
            reply = "😔 Извини, сейчас я не могу ответить."
        await update.message.reply_text(reply)
        save_ai_message(user_id, "assistant", reply)
