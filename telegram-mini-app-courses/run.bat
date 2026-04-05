@echo off
REM Script для быстрого запуска приложения на Windows

echo.
echo ════════════════════════════════════════════════════════════════
echo    🎓 Telegram Mini App для Онлайн-Курсов
echo    Запуск приложения на Windows...
echo ════════════════════════════════════════════════════════════════
echo.

REM Проверка Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Ошибка: Python не установлен или не в PATH
    echo.
    echo Решение:
    echo 1. Установите Python с https://www.python.org
    echo 2. При установке ОБЯЗАТЕЛЬНО отметьте "Add Python to PATH"
    echo 3. Перезагрузитесь и запустите этот скрипт заново
    echo.
    pause
    exit /b 1
)

echo ✅ Python найден

REM Переход в папку backend
cd backend

REM Проверка требований
echo.
echo 📦 Установка зависимостей...
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Ошибка при установке зависимостей
    pause
    exit /b 1
)

echo ✅ Зависимости установлены

REM Запуск Flask
echo.
echo 🚀 Запуск Flask сервера...
echo.
echo ════════════════════════════════════════════════════════════════
echo    ✅ Сервер запущен!
echo.
echo    📍 Главное приложение: http://localhost:5000
echo    📍 Админ панель:       http://localhost:5000/admin
echo    📍 API:               http://localhost:5000/api/courses
echo.
echo    ⚠️  Не закрывайте это окно! 
echo    Сервер должен быть запущен ВСЕ ВРЕМЯ
echo.
echo    Для остановки нажмите CTRL+C
echo ════════════════════════════════════════════════════════════════
echo.

python app.py

pause
