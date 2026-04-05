# ⚙️ УСТАНОВКА PYTHON

Если у вас еще не установлен Python - следуйте этим инструкциям.

## 🪟 Windows

### Способ 1: Официальный установщик (Рекомендуется)

1. **Откройте** https://www.python.org/downloads/
2. **Нажмите** "Download Python 3.x.x" (самая последняя версия)
3. **Запустите** установщик
4. **ВАЖНО**: Отметьте галочку "Add Python to PATH" ✅
5. **Нажмите** "Install Now"
6. **Дождитесь** завершения
7. **Перезагрузитесь**

### Способ 2: Microsoft Store (Проще)

1. **Откройте** Microsoft Store (Пуск → Microsoft Store)
2. **Введите** "Python"
3. **Выберите** Python 3.11 (или новую версию)
4. **Нажмите** "Получить"
5. **Дождитесь** установки

### Проверка installации

```cmd
python --version
```

Результат должен быть: `Python 3.x.x`

---

## 🍎 macOS

### Способ 1: Homebrew (Рекомендуется)

```bash
# Установка Homebrew (если не установлен)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Установка Python
brew install python3
```

### Способ 2: Официальный установщик

1. **Откройте** https://www.python.org/downloads/
2. **Скачайте** macOS installer
3. **Запустите** установщик
4. **Следуйте** инструкциям

### Проверка установки

```bash
python3 --version
```

Результат должен быть: `Python 3.x.x`

---

## 🐧 Linux (Ubuntu/Debian)

### Ubuntu/Debian

```bash
# Обновите пакеты
sudo apt update

# Установите Python3
sudo apt install python3 python3-pip

# Проверьте
python3 --version
pip3 --version
```

### Fedora

```bash
sudo dnf install python3 python3-pip

python3 --version
pip3 --version
```

### Arch

```bash
sudo pacman -S python python-pip

python --version
pip --version
```

---

## ✅ ВСЁ УСТАНОВЛЕНО?

После установки выполните:

```bash
# Для Windows
python --version
pip --version

# Для Mac/Linux
python3 --version
pip3 --version
```

Результат должен показать версию (например: `Python 3.11.0`)

---

## 📦 Установка зависимостей проекта

Когда Python установлен:

```bash
# Перейдите в папку проекта
cd telegram-mini-app-courses/backend

# Установите требуемые библиотеки
pip install -r requirements.txt
# или на Mac/Linux
pip3 install -r requirements.txt
```

---

## 🚀 Готово!

Теперь вы можете запустить приложение:

- **Windows**: Дважды нажмите `run.bat`
- **Mac/Linux**: `./run.sh`

---

## 🆘 Решение проблем

### "Python не найден" или "'python' is not recognized"

**Причина**: Python не добавлен в PATH

**Решение (Windows)**:
1. Откройте Start → System Properties
2. Advanced → Environment Variables
3. Нажмите "New" в System variables
4. Переменная: `PYTHON_PATH`
5. Значение: путь до Python (например `C:\Users\YourName\AppData\Local\Programs\Python\Python311`)
6. Перезагрузитесь

**Решение (Mac)**:
```bash
# Добавьте в ~/.zprofile или ~/.bash_profile:
export PATH="/usr/local/opt/python/libexec/bin:$PATH"
```

### "pip: command not found"

Используйте:
```bash
python -m pip --version
python -m pip install -r requirements.txt
```

### "Permission denied" на Mac/Linux

```bash
sudo pip3 install -r requirements.txt
```

---

## 💡 РЕКОМЕНДАЦИИ

- **Используйте Python 3.8+** - более старые версии могут давать ошибки
- **Используйте виртуальное окружение** для чистоты (опционально)
- **Обновляйте pip** перед установкой: `pip install --upgrade pip`

---

**Если всё еще не работает - проверьте README.md или GUIDE_RU.md** 🆘
