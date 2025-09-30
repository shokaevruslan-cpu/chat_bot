import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import modules.support_ai as support_ai
import modules.admin as admin
import modules.diary as diary
import modules.exercises as exercises
import modules.hotlines as hotlines
from config import TELEGRAM_TOKEN, ADMINS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_main_menu(user_id=None):
    buttons = [
        ["Мой дневник", "💬 Поддержка"],
        ["Упражнения", "☎️ Горячая линия"]
    ]
    if user_id and user_id in ADMINS:
        buttons.append(["Админ панель"])
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    context.user_data["section"] = "menu"
    await update.message.reply_text("Главное меню:", reply_markup=get_main_menu(user_id))


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text or ""
    user_id = update.message.from_user.id
    section = context.user_data.get("section", "menu")

    if section == "menu":
        if text == "Мой дневник":
            context.user_data["section"] = "diary"
            await diary.handle(update, context, get_main_menu(user_id))
        elif text == "Упражнения":
            context.user_data["section"] = "exercises"
            await exercises.handle(update, context, get_main_menu(user_id))
        elif text == "☎️ Горячая линия":
            context.user_data["section"] = "hotlines"
            await hotlines.handle(update, context, get_main_menu(user_id))
        elif text == "Админ панель":
            context.user_data["section"] = "admin"
            await admin.handle(update, context, get_main_menu(user_id))
        elif text == "💬 Поддержка":
            context.user_data["section"] = "support"
            await support_ai.handle(update, context, get_main_menu(user_id))
        else:
            await update.message.reply_text("Выберите пункт меню.", reply_markup=get_main_menu(user_id))

    elif section == "support":
        await support_ai.handle(update, context, get_main_menu(user_id))

    elif section == "admin":
        await admin.handle(update, context, get_main_menu(user_id))

    elif section == "diary":
        await diary.handle(update, context, get_main_menu(user_id))

    elif section == "exercises":
        await exercises.handle(update, context, get_main_menu(user_id))

    elif section == "hotlines":
        await hotlines.handle(update, context, get_main_menu(user_id))


def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))

    logger.info("🚀 Бот запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
