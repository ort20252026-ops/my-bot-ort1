#!/usr/bin/env python3
"""
Скрипт для быстрой проверки, что всё установлено правильно
"""

import sys
import os

def check_python():
    """Проверяем версию Python"""
    print("🐍 Проверка Python...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro} - ОК")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor} - ТУ СТАРО (нужен 3.8+)")
        return False

def check_flask():
    """Проверяем Flask"""
    print("🌶️  Проверка Flask...")
    try:
        import flask
        print(f"   ✅ Flask {flask.__version__} - ОК")
        return True
    except ImportError:
        print("   ❌ Flask не установлен")
        print("   Установите: pip install flask")
        return False

def check_cors():
    """Проверяем CORS"""
    print("🔗 Проверка Flask-CORS...")
    try:
        from flask_cors import CORS
        print("   ✅ Flask-CORS - ОК")
        return True
    except ImportError:
        print("   ❌ Flask-CORS не установлен")
        print("   Установите: pip install flask-cors")
        return False

def check_telegram():
    """Проверяем telegram bot"""
    print("🤖 Проверка python-telegram-bot...")
    try:
        from telegram import Update
        print("   ✅ python-telegram-bot - ОК")
        return True
    except ImportError:
        print("   ❌ python-telegram-bot не установлен")
        print("   Установите: pip install python-telegram-bot")
        return False

def check_app_files():
    """Проверяем наличие основных файлов"""
    print("📁 Проверка файлов приложения...")
    files = [
        'app.py',
        '../frontend/index.html',
        '../frontend/admin.html',
        '../frontend/static/style.css',
        '../frontend/static/script.js',
        '../frontend/static/admin-script.js'
    ]
    
    all_ok = True
    for file in files:
        filepath = os.path.join(os.path.dirname(__file__), 'backend', file)
        if os.path.exists(filepath):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} - НЕ НАЙДЕН")
            all_ok = False
    
    return all_ok

def main():
    print("\n" + "="*60)
    print("   🚀 ПРОВЕРКА УСТАНОВКИ ПРИЛОЖЕНИЯ")
    print("="*60 + "\n")
    
    checks = [
        check_python(),
        check_flask(),
        check_cors(),
        check_telegram(),
        check_app_files()
    ]
    
    print("\n" + "="*60)
    
    if all(checks):
        print("   ✅ ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ!")
        print("   Вы можете запустить: python app.py")
    else:
        print("   ❌ НекОТОРЫЕ ПРОВЕРКИ НЕ ПРОЙДЕНЫ")
        print("   Установите недостающие компоненты:")
        print("   pip install -r requirements.txt")
    
    print("="*60 + "\n")

if __name__ == '__main__':
    main()
