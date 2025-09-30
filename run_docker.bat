@echo off
REM ==============================
REM 🚀 Сборка и запуск Telegram Bot
REM ==============================

REM Переходим в папку проекта
cd /d C:\Users\Professional\Documents\GitHub\telegram-bot4\my_telegram_bot

echo 📦 Останавливаю старые контейнеры...
docker compose down

echo 🔨 Собираю и запускаю заново...
docker compose up -d --build

IF %ERRORLEVEL% NEQ 0 (
    echo ❌ Ошибка при сборке Docker!
    pause
    exit /b %ERRORLEVEL%
)

echo 📋 Проверяю, что контейнер видит папку utils...
docker exec telegram_psy_bot ls /app/utils

echo ==============================
echo ✅ Бот запущен! Логи ниже:
echo ==============================

docker logs -f telegram_psy_bot

pause
