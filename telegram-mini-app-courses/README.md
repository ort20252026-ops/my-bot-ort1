# 🎓 Telegram Mini App для Онлайн-Курсов

Полнофункциональное веб-приложение для управления онлайн-курсами внутри Telegram бота.

## 🎯 Особенности

✅ **Mini App** - прямая интеграция с Telegram  
✅ **Видео плеер** - встроенный YouTube плеер с полным функционалом  
✅ **Админ панель** - управление курсами и уроками  
✅ **Мобильный первый** - идеально на телефонах  
✅ **БЕЗ фреймворков** - чистый HTML/CSS/JavaScript  
✅ **Backend API** - Flask + JSON

---

## 📁 Структура проекта

```
telegram-mini-app-courses/
├── backend/
│   ├── app.py                 # Flask приложение (API)
│   ├── bot.py                 # Telegram бот
│   ├── requirements.txt        # Python зависимости
│   └── courses_data.json       # Хранилище данных (создается автоматически)
└── frontend/
    ├── index.html             # Главная страница (Mini App)
    ├── admin.html             # Админ панель
    └── static/
        ├── style.css          # Стили
        ├── script.js          # Логика приложения
        └── admin-script.js    # Логика админ панели
```

---

## 🚀 БЫСТРЫЙ СТАРТ (2 минуты)

### 1️⃣ Установка Python зависимостей

```bash
cd backend
pip install -r requirements.txt
```

### 2️⃣ Запуск Backend (Flask)

```bash
python app.py
```

Сервер запустится на `http://localhost:5000`

### 3️⃣ Открыть приложение

Откройте в браузере:
- **Главное приложение**: `http://localhost:5000`
- **Админ панель**: `http://localhost:5000/admin`

---

## 🤖 Создание Telegram Бота

### Шаг 1: Создайте бота в @BotFather

1. Откройте Telegram
2. Найдите **@BotFather**
3. Отправьте `/newbot`
4. Следуйте инструкциям
5. Скопируйте токен (что-то вроде `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`)

### Шаг 2: Добавьте токен в bot.py

```python
# В файле backend/bot.py найдите строку:
TELEGRAM_BOT_TOKEN = 'YOUR_BOT_TOKEN_HERE'

# Замените на:
TELEGRAM_BOT_TOKEN = '123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11'
```

### Шаг 3: Установите Menu Button в @BotFather

1. В @BotFather отправьте `/setmenubutton`
2. Выберите ваш бот
3. Отправьте текст кнопки: `🎓 Открыть Курсы`
4. Отправьте URL: `https://your-domain.com` (или `http://your-ip:5000`)

### Шаг 4: Запустите бота

```bash
python bot.py
```

---

## 👨‍💻 Назначение Администратора

### Метод 1: Через Telegram ID

1. Узнайте ваш Telegram ID:
   - Отправьте сообщение боту @userinfobot
   - Скопируйте ваш ID

2. Откройте `backend/app.py` и найдите:
```python
ADMIN_ID = '123456789'  # Замените на ваш ID
```

3. Откройте `backend/bot.py` и найдите:
```python
ADMIN_ID = '123456789'  # Замените на тот же ID
```

---

## 📝 Добавление Курсов И Уроков

### Вариант 1: Через Админ Панель (Лучший способ)

1. Откройте `http://localhost:5000/admin`
2. Введите название курса
3. Нажмите "Добавить Курс"
4. Добавляйте уроки к каждому курсу
5. Данные сохран автоматически

### Вариант 2: Через API (cURL)

**Добавить курс:**
```bash
curl -X POST http://localhost:5000/api/add_course \
  -H "Content-Type: application/json" \
  -d '{"title": "Python Для Начинающих", "description": "Полный курс Python"}'
```

**Добавить урок:**
```bash
curl -X POST http://localhost:5000/api/add_lesson \
  -H "Content-Type: application/json" \
  -d '{
    "course_id": 1,
    "title": "Урок 1: Hello World",
    "video_url": "https://youtu.be/jNQXAC9IVRw",
    "description": "Первый урок курса"
  }'
```

---

## 🎥 Форматы YouTube URL

Приложение поддерживает все форматы YouTube ссылок:

- ✅ `https://youtu.be/jNQXAC9IVRw`
- ✅ `https://www.youtube.com/watch?v=jNQXAC9IVRw`
- ✅ `https://www.youtube.com/watch?v=jNQXAC9IVRw&t=10s`
- ✅ `https://www.youtube.com/embed/jNQXAC9IVRw`

Все ссылки автоматически преобразуются в embed-формат.

---

## 🔧 API Эндпоинты

### Получение данных

```
GET /api/courses
  → Список всех курсов

GET /api/course/<id>
  → Получить конкретный курс

GET /api/check_admin/<user_id>
  → Проверить, админ ли пользователь
```

### Добавление

```
POST /api/add_course
  Body: {"title": "...", "description": "..."}

POST /api/add_lesson
  Body: {"course_id": 1, "title": "...", "video_url": "...", "description": "..."}
```

### Удаление

```
POST /api/delete_lesson
  Body: {"course_id": 1, "lesson_id": 1}

POST /api/delete_course
  Body: {"course_id": 1}
```

---

## 🌐 Развертывание в Production

### На Heroku (Бесплатно)

1. Установите Heroku CLI
2. Создайте `Procfile`:
```
web: gunicorn app:app
```

3. Установите gunicorn:
```bash
pip install gunicorn
```

4. Создайте `.gitignore`:
```
courses_data.json
*.pyc
__pycache__/
venv/
.DS_Store
```

5. Запушьте на Heroku:
```bash
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
git push heroku main
```

### На собственном сервере

1. Установите Python 3.8+
2. Используйте supervisor/systemd для автозапуска
3. Используйте nginx как reverse proxy
4. SSL сертификат от Let's Encrypt

---

## 📱 Тестирование Mini App

### Локально (для разработки)

1. Flask работает на `http://localhost:5000`
2. Откройте HTML файлы в браузере
3. Используйте DevTools для тестирования

### На реальном боте

1. Разверните приложение на сервер
2. Обновите WEBAPP_URL в bot.py
3. Выполните `/setmenubutton` в @BotFather
4. Нажимайте кнопку в боте

---

## 🐛 Решение проблем

### ❌ "Приложение отказывает в доступе"

- Проверьте, запущен ли Flask сервер
- Убедитесь, что порт 5000 свободен
- Проверьте URL в bot.py

### ❌ "Видео не загружается"

- Проверьте YouTube URL (должна быть публичная видео)
- Убедитесь в наличии интернета
- Попробуйте другое видео

### ❌ "Админ панель заблокирована"

- Проверьте ADMIN_ID в app.py и bot.py
- Убедитесь, что это ваш правильный Telegram ID

### ❌ "Данные теряются после перезагрузки"

- Flask автоматически сохраняет в `courses_data.json`
- Проверьте права доступа на папку
- Убедитесь, что файл не заблокирован

---

## 🎨 Кастомизация

### Изменение цветов

Откройте `frontend/static/style.css` и измените переменные:

```css
:root {
    --primary-color: #0088cc;      /* Основной синий */
    --secondary-color: #31a24c;    /* Зеленый */
    --danger-color: #e53935;       /* Красный */
}
```

### Изменение логотипа

Замените текст "📚 Мои Курсы" в `frontend/index.html`

### Добавление собственной лоики

Смотрите комментарии в `script.js` и `admin-script.js`

---

## 📄 Лицензия

Этот проект свободен для использования в личных целях.

---

## 💬 Поддержка

При возникновении проблем:
1. Проверьте все шаги выше
2. Убедитесь, что используются правильные версии Python и зависимостей
3. Посмотрите логи сервера (они выводятся в консоль)

---

## 🚀 Следующие шаги

1. **Добавьте свои курсы** через админ панель
2. **Поделитесь ботом** с друзьями
3. **Мониторьте активность** пользователей
4. **Развивайте сервис** - наслаждайтесь!

---

**Приложение создано с ❤️ для всех, кто хочет начать преподавать онлайн.**
