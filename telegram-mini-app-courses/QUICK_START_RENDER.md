# ⚡ БЫСТРАЯ ИНСТРУКЦИЯ: GitHub → Render

**Время: 10 минут. Следуйте шагам по порядку!**

---

## 🎯 ПОД КОНЕЦ БУДЕТ:

✅ Ваш код на GitHub  
✅ Приложение работает на Render  
✅ Telegram бот открывает Mini App  
✅ Всё работает из интернета 🌐  

---

## 📋 ШАГ 1: GitHub (3 минуты)

### 1.1 Откройте PowerShell/Terminal

```bash
cd c:\Users\user\Desktop\telegram-mini-app-courses
```

### 1.2 Инициализуйте git

```bash
git init
git add .
git commit -m "Initial commit: Telegram Mini App for Courses"
```

### 1.3 Создайте репозиторий на GitHub

1. Откройте https://github.com/new
2. Завит в "Repository name": `telegram-mini-app-courses`
3. Нажмите "Create repository"

### 1.4 Загрузите код

Скопируйте команды из GitHub (они выглядят так) и выполните:

```bash
git remote add origin https://github.com/YOUR_USERNAME/telegram-mini-app-courses.git
git branch -M main
git push -u origin main
```

⏸️ **СТОП**: замените `YOUR_USERNAME` на ваше имя на GitHub!

**Результат**: Код на GitHub ✅

---

## 🌐 ШАГ 2: Render (5 минут)

### 2.1 Откройте Render

Откройте https://render.com

### 2.2 Зарегистрируйтесь через GitHub

1. Нажмите "Sign up"
2. Выберите "Continue with GitHub"
3. Разрешите Render доступ

### 2.3 Создайте Web Service

1. На dashboard нажмите "+ New"
2. Выберите "Web Service"
3. Нажмите "Connect GitHub repository"
4. Выберите `telegram-mini-app-courses`
5. Нажмите "Connect"

### 2.4 Заполните настройки

Вставьте эти значения:

```
Name: telegram-mini-app

Environment: Python 3

Region: Frankfurt (Europe) или ваш регион

Build Command:
pip install -r backend/requirements.txt

Start Command:
cd backend && gunicorn -c gunicorn_config.py app:app

Plan: Free
```

Все остальное оставьте по умолчанию.

**Нажмите "Create Web Service"**

### 2.5 Добавьте переменные окружения

После создания service:

1. Откройте вкладку "Environment"
2. Нажмите "Add Environment Variable"
3. Добавьте 3 переменные:

| Key | Value |
|-----|-------|
| BOT_TOKEN | 8072237017:AAHKxLznmEVzKy0YU8HVJbPSnUZg8zDydJU |
| ADMIN_ID | 123456789 |
| FLASK_ENV | production |

4. Нажмите "Save"

**Service начнет перестраиваться** ⏳

### 2.6 Дождитесь "Live" статуса

В левом верхнем углу статус должен быть **зеленый "Live"** ✅

Это займет 3-5 минут.

---

## 🧪 ШАГ 3: Проверка (2 минуты)

### Вариант 1: Прямое тестирование

Откройте в браузере:
```
https://telegram-mini-app-xxxxx.onrender.com
```

(Скопируйте URL из поля "Render" на странице service)

**Должна открыться главная страница приложения!** 📱

### Вариант 2: Через Telegram бота

Откройте в Telegram вашего бота и отправьте:
```
/start
```

Должна появиться кнопка "🎓 Открыть Курсы" с вашим Render URL!

---

## 🎊 ГОТОВО!

Если оба варианта работают - **поздравляем!** 🎉

Ваше приложение **ЖИВО В ИНТЕРНЕТЕ**! 🚀

---

## 📝 ДАЛЬШЕ:

### Добавьте свои курсы

Откройте админ панель:
```
https://telegram-mini-app-xxxxx.onrender.com/admin
```

Добавляйте курсы и уроки!

### Обновляйте код

Все просто:

```bash
# Измените файлы как хотите

# Загрузите на GitHub
git add .
git commit -m "Ваше описание изменений"
git push origin main
```

Render **АВТОМАТИЧЕСКИ** перестроится! 🔄

### Добавьте пользователей

Поделитесь ботом:
```
https://t.me/my_bot (замените на имя вашего бота)
```

---

## ⚠️ ВАЖНО!

### Ваш URL на Render

```
https://telegram-mini-app-xxxxx.onrender.com
```

Откройте страницу service на Render и скопируйте **точный URL**!

Он используется везде в Telegram боте.

### Если URL поменяется

Если вы захотите свой домен, это отдельне обсуждение.

На бесплатном плане Render URL **постоянный**.

---

## 🆘 ПРОБЛЕМЫ?

### Ошибка при deploy

Смотрите "Logs" на странице service.
Там будурт красные ошибки с деталями.

Исправьте в коде → `git push` → перестроится

### Приложение медленное

На бесплатном плане Render "засыпает" после 15 минут.
Первый запрос поднимает его - это нормально.

### Видео не работает

- Проверьте YouTube URL
- Убедитесь что видео публичное
- Попробуйте другое видео

---

## 📚 ПОЛНАЯ ДОКУМЕНТАЦИЯ

Если нужно больше инфо:
- `README.md` - основное руководство
- `DEPLOY_RENDER.md` - детальная инструкция
- `API_DOCS.md` - документация API
- `GUIDE_RU.md` - полный гайд

---

**✨ Вы готовы! Удачи в разработке! ✨**
