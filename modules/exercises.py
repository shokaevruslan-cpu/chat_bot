from telegram import ReplyKeyboardMarkup

async def handle(update, context, main_menu):
    text = update.message.text or ""

    # Меню упражнений
    if text == "Упражнения":
        context.user_data["section"] = "exercises"
        menu = ReplyKeyboardMarkup(
            [["Видео 1", "Видео 2"], ["Назад"]],
            resize_keyboard=True
        )
        await update.message.reply_text("Выбери упражнение:", reply_markup=menu)

    elif text == "Видео 1":
        try:
            await update.message.reply_video(open("videos/video1.mp4", "rb"))
        except Exception as e:
            await update.message.reply_text(f"Ошибка при отправке видео 1: {e}")

    elif text == "Видео 2":
        try:
            await update.message.reply_video(open("videos/video2.mp4", "rb"))
        except Exception as e:
            await update.message.reply_text(f"Ошибка при отправке видео 2: {e}")

    elif text == "Назад":
        context.user_data["section"] = "menu"
        await update.message.reply_text("Главное меню:", reply_markup=main_menu)
