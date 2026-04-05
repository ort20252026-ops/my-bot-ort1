#!/bin/bash

# Script для быстрого запуска приложения на Mac/Linux

echo ""
echo "══════════════════════════════════════════════════════════════════"
echo "   🎓 Telegram Mini App для Онлайн-Курсов"
echo "   Запуск приложения на Mac/Linux..."
echo "══════════════════════════════════════════════════════════════════"
echo ""

# Проверка Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Ошибка: Python3 не установлен"
    echo ""
    echo "Решение для Mac:"
    echo "  brew install python3"
    echo ""
    echo "Решение для Linux (Ubuntu/Debian):"
    echo "  sudo apt-get install python3 python3-pip"
    echo ""
    exit 1
fi

echo "✅ Python найден: $(python3 --version)"

# Переход в папку backend
cd backend

# Проверка требований
echo ""
echo "📦 Установка зависимостей..."
python3 -m pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Ошибка при установке зависимостей"
    exit 1
fi

echo "✅ Зависимости установлены"

# Запуск Flask
echo ""
echo "🚀 Запуск Flask сервера..."
echo ""
echo "══════════════════════════════════════════════════════════════════"
echo "   ✅ Сервер запущен!"
echo ""
echo "   📍 Главное приложение: http://localhost:5000"
echo "   📍 Админ панель:       http://localhost:5000/admin"
echo "   📍 API:               http://localhost:5000/api/courses"
echo ""
echo "   ⚠️  Не закрывайте это окно!"
echo "   Сервер должен быть запущен ВСЕ ВРЕМЯ"
echo ""
echo "   Для остановки нажмите CTRL+C"
echo "══════════════════════════════════════════════════════════════════"
echo ""

python3 app.py
