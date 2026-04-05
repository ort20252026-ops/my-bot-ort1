# ⚙️ КОНФИГУРАЦИЯ - БЫСТРЫЙ КОПИПАСТ

Используйте эти параметры для Telegram Mini App на Render.

---

## 🤖 TELEGRAM БОТ

### Токен бота
```
8072237017:AAHKxLznmEVzKy0YU8HVJbPSnUZg8zDydJU
```

### Ссылка на приложение (Render)
```
https://my-course-app-8w99.onrender.com
```

### Admin ID
```
123456789
```

⚠️ **Замените 123456789 на ВАШ Telegram ID!**

Узнайте свой ID:
1. Откройте Telegram
2. Найдите бота @userinfobot
3. Отправьте любое сообщение
4. Скопируйте ваш User ID

---

## 🌐 RENDER ПЕРЕМЕННЫЕ ОКРУЖЕНИЯ

Добавьте в Render на странице "Environment":

```
BOT_TOKEN = 8072237017:AAHKxLznmEVzKy0YU8HVJbPSnUZg8zDydJU

WEBAPP_URL = https://my-course-app-8w99.onrender.com

ADMIN_ID = 123456789

FLASK_ENV = production

PORT = 5000
```

---

## 🔨 RENDER BUILD/START команды

### Build Command
```bash
pip install -r backend/requirements.txt
```

### Start Command
```bash
cd backend && gunicorn -c gunicorn_config.py app:app
```

---

## 📁 ФАЙЛЫ ДЛЯ GITHUB

Все эти файлы должны быть в репозитории:

```
telegram-mini-app-courses/
├── .env
├── .gitignore
├── Procfile
├── README.md
├── DEPLOY_RENDER.md
├── backend/
│   ├── app.py
│   ├── bot.py
│   ├── requirements.txt
│   ├── runtime.txt
│   └── gunicorn_config.py
└── frontend/
    ├── index.html
    ├── admin.html
    └── static/
        ├── style.css
        ├── script.js
        └── admin-script.js
```

---

## 🔗 ВАЖНЫЕ ССЫЛКИ

| Ссылка | Назначение |
|--------|-----------|
| https://github.com/new | Создать GitHub репозиторий |
| https://render.com | Render dashboard |
| https://t.me/BotFather | Создать Telegram бота |
| https://t.me/userinfobot | Узнать свой Telegram ID |
| https://my-course-app-8w99.onrender.com | Ваше приложение |
| https://my-course-app-8w99.onrender.com/admin | Админ панель |

---

## 📝 КОМАНДЫ TELEGRAM БОТА

После развертывания эти команды работают:

```
/start     - Начать (показывает кнопку Mini App)
/courses   - Мои курсы
/admin     - Админ панель (только для ADMIN_ID)
/help      - Справка
```

---

## 💾 ЛОКАЛЬНОЕ ТЕСТИРОВАНИЕ

Перед заливкой на GitHub:

```bash
# Установить зависимости
pip install -r backend/requirements.txt

# Запустить Flask
cd backend
python app.py

# В браузере откройте:
# http://localhost:5000
```

---

## 🚀 FULL DEPLOY CHECKLIST

```bash
# 1. Инициализация git
git init

# 2. Добавить все файлы
git add .

# 3. Первый коммит
git commit -m "Initial commit: Telegram Mini App"

# 4. Подключить GitHub репозиторий
git remote add origin https://github.com/YOUR_USERNAME/telegram-mini-app-courses.git

# 5. Отправить на GitHub
git push -u origin main
```

**Замените YOUR_USERNAME на вашу учетную запись GitHub**

---

## 📊 ИНФОРМАЦИЯ О ВЕРСИЯХ

| Компонент | Версия |
|-----------|--------|
| Python | 3.11.7 |
| Flask | 2.3.3 |
| Flask-CORS | 4.0.0 |
| python-telegram-bot | 20.3 |
| gunicorn | 21.2.0 |
| Node.js | N/A (frontend на vanilla JS) |

---

## 🔧 ФАЙЛ .env (для локального тестирования)

Создайте файл `.env` в корне проекта:

```env
BOT_TOKEN=8072237017:AAHKxLznmEVzKy0YU8HVJbPSnUZg8zDydJU
WEBAPP_URL=https://my-course-app-8w99.onrender.com
ADMIN_ID=123456789
FLASK_ENV=production
PORT=5000
```

---

## 🎓 ПРИМЕР ДОБАВЛЕНИЯ КУРСА

API endpoint для добавления курса:

```bash
curl -X POST https://my-course-app-8w99.onrender.com/api/add_course \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Python для начинающих",
    "description": "Полный курс Python"
  }'
```

---

## 📱 ТЕСТИРОВАНИЕ В TELEGRAM

1. Найдите вашего бота в Telegram
2. Отправьте `/start`
3. Нажмите кнопку "🎓 Открыть Курсы"
4. Должно открыться приложение на Render ✅

---

## 🎯 ПОСЛЕДОВАТЕЛЬНОСТЬ ДЕЙСТВИЙ

1. ✅ Подготовьте код (уже готов)
2. ✅ Создайте GitHub репозиторий
3. ✅ Загрузите код на GitHub
4. ✅ Создайте Render service
5. ✅ Добавьте переменные окружения
6. ✅ Дождитесь "Live" статуса
7. ✅ Протестируйте приложение
8. ✅ Поделитесь с друзьями!

---

## 🆘 ЕСЛИ ЧТО-ТО НЕ РАБОТАЕТ

### Deploy failed
→ Смотрите Logs на Render

### Приложение не открывается
→ Проверьте URL в Telegram боте

### Видео не загружается
→ Проверьте YouTube URL и интернет

### Админ панель не работает
→ Проверьте ADMIN_ID в .env

---

## 📞 ДОКУМЕНТАЦИЯ

| Файл | Содержание |
|------|-----------|
| README.md | Основное руководство |
| DEPLOY_RENDER.md | Детальная инструкция Render |
| QUICK_START_RENDER.md | Быстрый старт |
| API_DOCS.md | Документация API |
| GUIDE_RU.md | Полный гайд на русском |

---

**Ваше приложение готово к Production! 🚀**
