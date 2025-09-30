# config.py
import os
from dotenv import load_dotenv

# Загружаем .env в окружение
load_dotenv()

# 🔹 Основные настройки
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

# 🔹 База данных
DATABASE_URL = os.getenv("DATABASE_URL", "postgres://bot_user:bot_pass@db:5432/bot_db")

# 🔹 AI провайдеры
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# 🔹 Админы (через запятую в .env, например ADMINS=123456789,987654321)
ADMINS = [int(x) for x in os.getenv("ADMINS", "").split(",") if x.strip().isdigit()]

