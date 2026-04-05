# 🚀 3-2-1 START!

**ВСЕ ЧТО НУЖНО СДЕЛАТЬ ДО ЗАПУСКА**

---

## 3️⃣ ЭТАПА

### ЭТАП 1: GitHub (копипастите команды)

```powershell
cd c:\Users\user\Desktop\telegram-mini-app-courses

git init
git add .
git commit -m "Initial commit"

# Создайте репо на https://github.com/new
# Скопируйте эти команды (ниже) с GitHub страницы:

git remote add origin https://github.com/YOUR_USERNAME/telegram-mini-app-courses.git
git branch -M main
git push -u origin main
```

⏸️ **Замените YOUR_USERNAME на ваше имя GitHub!**

### ЭТАП 2: Render

1. https://render.com → Sign up with GitHub
2. "+ New" → "Web Service"
3. Выберите репо `telegram-mini-app-courses`
4. Копируйте в поле "Build Command":
```
pip install -r backend/requirements.txt
```
5. Копируйте в поле "Start Command":
```
cd backend && gunicorn -c gunicorn_config.py app:app
```
6. Нажмите "Create Web Service"
7. Ждите...

### ЭТАП 3: Переменные Render

1. На странице service → "Environment"
2. Добавьте 3 переменные:
   - `BOT_TOKEN` = `8072237017:AAHKxLznmEVzKy0YU8HVJbPSnUZg8zDydJU`
   - `ADMIN_ID` = `123456789`
   - `FLASK_ENV` = `production`
3. Сохраните → Ждите перестройки

---

## 2️⃣ ПРОВЕРКИ

### 1. Приложение Live?
- Статус должен быть зеленый "Live" ✅

### 2. Откройте приложение
```
https://telegram-mini-app-xxxxx.onrender.com
```
Видите главную страницу? ✅

### 3. Откройте админ панель
```
https://telegram-mini-app-xxxxx.onrender.com/admin
```
Видите форму добавления курса? ✅

---

## 1️⃣ ФИНАЛ

Откройте Telegram бота и отправьте:
```
/start
```

**Видите кнопку "🎓 Открыть Курсы"?**

**ДА? 🎉 ВСЕ РАБОТАЕТ!**

---

## ✅ ГОТОВО!

Приложение **ЖИВО В ИНТЕРНЕТЕ** 🌐

**Дальше:**
1. Добавляйте курсы через /admin
2. Поделитесь ботом с друзьями
3. Обновляйте код (git push → автоматически перестраивается)

---

## 📞 ЕСЛИ ЧТО-ТО НЕ РАБОТАЕТ

### Deploy failed?
→ Смотрите **Logs** на Render страницe

### Не видите кнопку в Telegram?
→ Проверьте BOT_TOKEN в переменных Render

### Видео не загружается?
→ YouTube URL должна быть публичной

**Более подробно смотрите DEPLOY_RENDER.md** 📖

---

## 🎯 КРАТКАЯ СПРАВКА

| Сервис | URL |
|--------|-----|
| GitHub | https://github.com/new |
| Render | https://render.com |
| Ваше приложение | https://telegram-mini-app-xxxxx.onrender.com |

| Параметр | Значение |
|----------|----------|
| BOT_TOKEN | 8072237017:AAHKxLznmEVzKy0YU8HVJbPSnUZg8zDydJU |
| ADMIN_ID | 123456789 |
| WEBAPP_URL | https://my-course-app-8w99.onrender.com |

---

**ВСЕ ГОТОВО! НАЧНИТЕ СЕЙЧАС! 🚀**
