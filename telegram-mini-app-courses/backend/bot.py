import logging
import os
from telegram import Update, WebAppInfo, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
from telegram.constants import ParseMode

# Включаем логирование
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ============ КОНСТАНТЫ ============
TELEGRAM_BOT_TOKEN = os.environ.get('BOT_TOKEN', '8072237017:AAHKxLznmEVzKy0YU8HVJbPSnUZg8zDydJU')
WEBAPP_URL = os.environ.get('WEBAPP_URL', 'https://my-bot-ort.onrender.com')
ADMIN_ID = os.environ.get('ADMIN_ID', '123456789')

# ============ ОБРАБОТЧИКИ КОМАНД ============
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка команды /start"""
    user = update.effective_user
    
    keyboard = [
        [
            InlineKeyboardButton(
                "🎓 Открыть Курсы",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        f"👋 Привет, {user.first_name}!\n\n"
        "Добро пожаловать в приложение онлайн-курсов! 📚\n\n"
        "Нажми кнопку ниже, чтобы начать обучение:",
        reply_markup=reply_markup
    )

async def courses(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка команды /courses"""
    keyboard = [
        [
            InlineKeyboardButton(
                "📚 Перейти к Курсам",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "Откройте приложение, чтобы увидеть все доступные курсы:",
        reply_markup=reply_markup
    )

async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка команды /admin"""
    user_id = str(update.effective_user.id)
    
    if user_id == ADMIN_ID:
        keyboard = [
            [
                InlineKeyboardButton(
                    "⚙️ Админ Панель",
                    web_app=WebAppInfo(url=f"{WEBAPP_URL}/admin")
                )
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            "🔐 Добро пожаловать в админ панель!\n\n"
            "Отсюда вы можете управлять курсами и уроками.",
            reply_markup=reply_markup
        )
    else:
        await update.message.reply_text(
            "❌ У вас нет доступа к админ панели. "
            "Обратитесь к создателю приложения."
        )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка команды /help"""
    help_text = (
        "📖 *Справка*\n\n"
        "Доступные команды:\n\n"
        "/start - Начать работу с приложением\n"
        "/courses - Открыть список курсов\n"
        "/admin - Открыть админ панель (только для администратора)\n"
        "/help - Показать эту справку\n\n"
        "💡 Совет: Используйте главное меню ниже для быстрого доступа"
    )
    
    await update.message.reply_text(help_text, parse_mode=ParseMode.MARKDOWN)

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка неизвестных команд"""
    await update.message.reply_text(
        "😕 Я не понимаю эту команду.\n\n"
        "Используйте /help для справки или нажмите кнопку меню."
    )

# ============ НАСТРОЙКА ГЛАВНОГО МЕНЮ ============
async def setup_menu(application: Application) -> None:
    """Настройка главного меню бота"""
    from telegram import BotCommand
    
    commands = [
        BotCommand("start", "Начать работу"),
        BotCommand("courses", "Мои курсы"),
        BotCommand("admin", "Админ панель"),
        BotCommand("help", "Справка"),
    ]
    
    await application.bot.set_my_commands(commands)

# ============ ОСНОВНАЯ ФУНКЦИЯ ============
async def main():
    """Запуск бота"""
    print("\n" + "="*60)
    print("   🤖 Запуск Telegram Бота")
    print("="*60)
    
    # Проверка токена
    if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN.startswith('YOUR_BOT'):
        print("❌ Ошибка: Токен не установлен!")
        print("   Установите переменную окружения BOT_TOKEN")
        return
    
    print(f"✅ Токен загружен")
    print(f"📍 WEBAPP_URL: {WEBAPP_URL}")
    print(f"🔐 ADMIN_ID: {ADMIN_ID}\n")
    
    # Создание приложения
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Добавление обработчиков
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("courses", courses))
    application.add_handler(CommandHandler("admin", admin))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.COMMAND, unknown))
    
    # Настройка меню
    await setup_menu(application)
    
    # Запуск бота
    print("✅ Бот запущен успешно!")
    print("   Нажмите CTRL+C для остановки\n")
    
    await application.run_polling()

if __name__ == '__main__':
    import asyncio
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n✅ Бот остановлен")
