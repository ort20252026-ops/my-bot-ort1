# 🎓 Telegram Mini App для Онлайн-Курсов - ИНДЕКС

**Полное руководство по файлам и структуре проекта**

---

## 📁 СТРУКТУРА ПРОЕКТА

```
telegram-mini-app-courses/
│
├── 📌 ГЛАВНЫЕ ФАЙЛЫ (Начните отсюда!)
│   ├── README.md              ← Основное руководство
│   ├── GUIDE_RU.md            ← Полное РУССКОЕ руководство
│   ├── SETUP_PYTHON.md        ← Установка Python
│   └── INDEX.md               ← Этот файл (навигация)
│
├── 🚀 ЗАПУСК ПРИЛОЖЕНИЯ
│   ├── run.bat                ← Запуск на Windows (двойной клик)
│   └── run.sh                 ← Запуск на Mac/Linux
│
├── 📚 ДОКУМЕНТАЦИЯ
│   ├── API_DOCS.md            ← Документация всех API endpoints
│   └── .env.example           ← Пример файла конфигурации
│
├── 🔙 BACKEND (Python/Flask)
│   └── backend/
│       ├── app.py             ← Главный Flask сервер (ГЛАВНЫЙ!)
│       ├── bot.py             ← Telegram бот
│       ├── requirements.txt    ← Python зависимости
│       ├── quick_test.py       ← Проверка установки
│       ├── api_test.py         ← Тестирование API
│       ├── courses_data.json        ← Данные (создается автоматически)
│       └── courses_data.example.json ← Пример данных
│
├── 🎨 FRONTEND (HTML/CSS/JS)
│   └── frontend/
│       ├── index.html         ← Главная страница (Mini App)
│       ├── admin.html         ← Админ панель
│       └── static/
│           ├── style.css      ← Все стили приложения
│           ├── script.js      ← Логика главного приложения
│           └── admin-script.js ← Логика админ панели
│
├── 🔧 КОНФИГУРАЦИЯ
│   ├── .gitignore             ← Файлы для git
│   └── .env.example           ← Переменные окружения
│
└── 📋 ЭТОТ КАТАЛОГ
    └── (Все файлы читаемы на GitHub и VS Code)
```

---

## 🚀 БЫСТРЫЙ СТАРТ (ВЫ ЗДЕСЬ!)

### ШАГ 1: Прочитайте [GUIDE_RU.md](GUIDE_RU.md)
Полное пошаговое руководство на русском.

### ШАГ 2: Установите Python
если его еще нет → [SETUP_PYTHON.md](SETUP_PYTHON.md)

### ШАГ 3: Запустите приложение
- **Windows**: двойной клик на `run.bat`
- **Mac/Linux**: `./run.sh`

### ШАГ 4: Откройте приложение
```
http://localhost:5000
```

### ШАГ 5: Добавьте свои курсы
```
http://localhost:5000/admin
```

---

## 📚 ДОКУМЕНТАЦИЯ (ПО ТЕМАМ)

### Для Новичков 👶
1. **[GUIDE_RU.md](GUIDE_RU.md)** - Начните здесь! Пошаговое руководство
2. **[SETUP_PYTHON.md](SETUP_PYTHON.md)** - Если Python не установлен
3. **[README.md](README.md)** - Обзор и структура проекта

### Для Разработчиков 👨‍💻
1. **[API_DOCS.md](API_DOCS.md)** - Полная документация API
2. **[backend/app.py](backend/app.py)** - Backend код с комментариями
3. **[frontend/static/script.js](frontend/static/script.js)** - Frontend логика

### Для DevOps 🚀
1. **[README.md](README.md)** - Раздел "Развертывание в Production"
2. **[.env.example](.env.example)** - Конфигурация переменных
3. **[backend/requirements.txt](backend/requirements.txt)** - Зависимости

---

## 📖 ОСНОВНЫЕ ФАЙЛЫ

### Backend

| Файл | Назначение | Важность |
|------|-----------|---------|
| [app.py](backend/app.py) | Flask сервер + API | 🔴 КРИТИЧНО |
| [bot.py](backend/bot.py) | Telegram бот | 🟠 Важно |
| [requirements.txt](backend/requirements.txt) | Python пакеты | 🔴 КРИТИЧНО |
| [quick_test.py](backend/quick_test.py) | Проверка установки | 🟡 Полезно |
| [api_test.py](backend/api_test.py) | Тестирование API | 🟡 Полезно |

### Frontend

| Файл | Назначение | Важность |
|------|-----------|---------|
| [index.html](frontend/index.html) | Главная страница | 🔴 КРИТИЧНО |
| [admin.html](frontend/admin.html) | Админ панель | 🔴 КРИТИЧНО |
| [style.css](frontend/static/style.css) | Стили | 🟠 Важно |
| [script.js](frontend/static/script.js) | Логика приложения | 🔴 КРИТИЧНО |
| [admin-script.js](frontend/static/admin-script.js) | Логика админа | 🔴 КРИТИЧНО |

---

## 🎯 ЧТО ДЕЛАЕТ КАЖДЫЙ ФАЙЛ

### app.py (Backend - Flask)

```python
# Запуск: python app.py
# Функции:
✅ GET /api/courses            → Список всех курсов
✅ POST /api/add_course        → Добавить курс
✅ POST /api/add_lesson        → Добавить урок
✅ POST /api/delete_lesson     → Удалить урок
✅ GET /api/check_admin        → Проверить админа
✅ Раздача index.html и admin.html
✅ Автосохранение в courses_data.json
```

### bot.py (Telegram Bot)

```python
# Запуск: python bot.py
# Функции:
✅ /start      → Приветствие + кнопка Mini App
✅ /courses    → Быстрый доступ к курсам
✅ /admin      → Админ панель (только для админа)
✅ /help       → Справка по командам
✅ Главное меню бота
```

### index.html (Главная страница Mini App)

```html
<!-- Открывается в Telegram -->
<!-- Функции:
✅ Список курсов (карточки)
✅ Открытие уроков
✅ YouTube плеер
✅ Telegram WebApp API интеграция
→ Вызывает: script.js
```

### admin.html (Админ панель)

```html
<!-- Открывается по URL /admin -->
<!-- Функции:
✅ Добавление курсов
✅ Добавление уроков
✅ Удаление курсов и уроков
✅ Просмотр всех данных
→ Вызывает: admin-script.js
```

### style.css (Стили)

```css
/* Вся красота приложения */
✅ Мобильный дизайн (mobile-first)
✅ Темный режим поддержка
✅ Плавные переходы
✅ Telegram-like интерфейс
✅ Адаптивность под экраны
```

### script.js (Логика приложения)

```javascript
// Главная логика пользователя
✅ Загрузка курсов
✅ Переключение между страницами
✅ Открытие видео плеера
✅ Telegram WebApp API
✅ Проверка админа
```

### admin-script.js (Логика админа)

```javascript
// Логика управления курсами
✅ CRUD операции
✅ API вызовы
✅ Валидация данных
✅ Сообщения об ошибках
```

---

## 🔄 КАК ВСЕ РАБОТАЕТ ВМЕСТЕ

```
┌─────────────────────────────────────────┐
│        TELEGRAM БОТ (@my_bot)           │
│                                         │
│  /start → Кнопка "Открыть Курсы"       │
└─────────────────────┬───────────────────┘
                      │ Нажимает кнопку
                      ↓
┌─────────────────────────────────────────┐
│    TELEGRAM MINI APP (WebView)          │
│    http://localhost:5000                │
│                                         │
│  ┌──────────────────────────────────┐   │
│  │  index.html (script.js)          │   │
│  │  Список курсов                   │   │
│  │  - Курс 1                        │   │
│  │  - Курс 2                        │   │
│  └────────┬──────────────────────────┘   │
│           │ Нажимает на курс             │
│           ↓                              │
│  ┌──────────────────────────────────┐   │
│  │  Список уроков                   │   │
│  │  - Урок 1                        │   │
│  │  - Урок 2                        │   │
│  └────────┬──────────────────────────┘   │
│           │ Нажимает на урок             │
│           ↓                              │
│  ┌──────────────────────────────────┐   │
│  │  YouTube Плеер                   │   │
│  │  [████████░░░░░░░] - 50%        │   │
│  │  Полный функционал YouTube       │   │
│  └──────────────────────────────────┘   │
│                                         │
└─────────────────┬───────────────────────┘
                  │ API запросы
                  ↓
┌─────────────────────────────────────────┐
│    FLASK BACKEND (app.py)               │
│    JSON API на localhost:5000           │
│                                         │
│    GET /api/courses                     │
│    POST /api/add_course                 │
│    POST /add_lesson                     │
│    POST /delete_lesson                  │
└─────────────────┬───────────────────────┘
                  │ Чтение/Запись
                  ↓
┌─────────────────────────────────────────┐
│    БАЗА ДАННЫХ (courses_data.json)      │
│                                         │
│    {                                    │
│      "courses": [					    │
│        {							    │
│          "id": 1,					    │
│          "title": "Python",		    │
│          "lessons": [...]			    │
│        }							    │
│      ]								    │
│    }								    │
└─────────────────────────────────────────┘
```

---

## 💡 ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ

### Добавление новых курсов

**Способ 1: Админ панель (ЛЕГКО)**
1. Откройте `http://localhost:5000/admin`
2. Введите название курса
3. Нажмите "Добавить Курс"

**Способ 2: API (для интеграции)**
```bash
curl -X POST http://localhost:5000/api/add_course \
  -H "Content-Type: application/json" \
  -d '{"title": "My Course"}'
```

### Добавление видео

Поддерживаемые YouTube форматы:
```
✅ https://youtu.be/jNQXAC9IVRw
✅ https://www.youtube.com/watch?v=jNQXAC9IVRw
✅ https://www.youtube.com/watch?v=jNQXAC9IVRw&t=10s
```

### Кастомизация

**Изменить цвета**:
Откройте `frontend/static/style.css`:
```css
:root {
    --primary-color: #0088cc;    /* Измени на свой */
    --secondary-color: #31a24c;
    --danger-color: #e53935;
}
```

**Изменить название приложения**:
Откройте `frontend/index.html`:
```html
<h1 class="header-title">📚 Мои Курсы</h1>
<!-- Измени "Мои Курсы" на своё название -->
```

---

## 🆘 РЕШЕНИЕ ПРОБЛЕМ

### Приложение не запускается

1. Проверьте Python: `python --version`
2. Установите зависимости: `pip install -r backend/requirements.txt`
3. Запустите тест: `python backend/quick_test.py`

### Не могу открыть админ панель

1. Убедитесь, что Flask запущен
2. Откройте `backend/app.py` и проверьте ADMIN_ID
3. Смотрите README.md раздел "Назначение Администратора"

### Видео не загружается

1. Проверьте интернет
2. Убедитесь, что видео публичное (не приватное)
3. Попробуйте другое видео

### Полезные файлы для диагностики

- [backend/quick_test.py](backend/quick_test.py) - проверка установки
- [backend/api_test.py](backend/api_test.py) - тестирование API

---

## 📦 ЗАВИСИМОСТИ

| Пакет | Версия | Назначение |
|-------|--------|-----------|
| Flask | 2.3.3 | Web framework |
| Flask-CORS | 4.0.0 | Cross-origin запросы |
| python-telegram-bot | 20.3 | Telegram Bot API |

Установка:
```bash
pip install -r backend/requirements.txt
```

---

## 🌐 РАЗВЕРТЫВАНИЕ

### Локально
```bash
python app.py
http://localhost:5000
```

### На Heroku
```bash
heroku create my-app
git push heroku main
```

### На собственном сервере
Смотрите [README.md](README.md) раздел "Развертывание в Production"

---

## 📞 ТЕХНИЧЕСКАЯ ПОДДЕРЖКА

### Если что-то не работает:

1. **Сначала читайте**: [GUIDE_RU.md](GUIDE_RU.md)
2. **Потом проверите**: [README.md](README.md)
3. **Для API**: [API_DOCS.md](API_DOCS.md)
4. **Для Python**: [SETUP_PYTHON.md](SETUP_PYTHON.md)

### Полезные команды

```bash
# Проверить Python
python --version

# Установить зависимости
pip install -r backend/requirements.txt

# Запустить тест
python backend/quick_test.py

# Тестировать API
python backend/api_test.py

# Запустить Flask
python backend/app.py

# Запустить бота
python backend/bot.py
```

---

## 📊 СТАТИСТИКА ПРОЕКТА

- **Строк кода**: ~2000+
- **Файлов**: 8 основных файлов
- **Функций API**: 7 endpoints
- **Поддерживаемые браузеры**: Все современные
- **Мобильная оптимизация**: ✅ 100%
- **Telegram WebApp совместимость**: ✅ Полная

---

## ✅ КОНТРОЛЬНЫЙ СПИСОК

Убедитесь, что вы выполнили:

- [ ] Установлен Python 3.8+
- [ ] Установлены зависимости (`pip install -r backend/requirements.txt`)
- [ ] Запущен Flask (`python backend/app.py`)
- [ ] Открыто http://localhost:5000
- [ ] Добавлены пробные курсы
- [ ] Создан Telegram бот (@BotFather)
- [ ] Добавлен токен бота в `bot.py`
- [ ] Добавлен ADMIN_ID
- [ ] Запущен бот (`python backend/bot.py`)
- [ ] Открыто приложение в Telegram

---

## 🎉 ГОТОВО!

Вы готовы к использованию приложения!

**Начните с**: [GUIDE_RU.md](GUIDE_RU.md)

---

**v1.0.0 - 2024**
