# API ДОКУМЕНТАЦИЯ

Полная документация всех API endpoints приложения.

## 📍 Base URL

```
http://localhost:5000
```

Для production замените на ваш домен.

---

## 📚 Endpoints

### 1. Получить все курсы

```http
GET /api/courses
```

**Описание**: Получить список всех курсов

**Response** (200 OK):
```json
[
  {
    "id": 1,
    "title": "Python для Начинающих",
    "description": "Полный курс Python",
    "lessons": [
      {
        "id": 1,
        "title": "Урок 1: Hello World",
        "video_url": "https://www.youtube.com/embed/jNQXAC9IVRw",
        "description": "Первый урок",
        "created_at": "2024-01-01T10:00:00"
      }
    ],
    "created_at": "2024-01-01T09:00:00"
  }
]
```

---

### 2. Получить конкретный курс

```http
GET /api/course/<id>
```

**Описание**: Получить один курс по ID

**Parameters**:
- `id` (integer) - ID курса

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "Python для Начинающих",
  "description": "Полный курс Python",
  "lessons": [...],
  "created_at": "2024-01-01T09:00:00"
}
```

**Response** (404 Not Found):
```json
{"error": "Course not found"}
```

---

### 3. Добавить новый курс

```http
POST /api/add_course
```

**Описание**: Создать новый курс

**Request Body**:
```json
{
  "title": "Новый курс",
  "description": "Описание курса (опционально)"
}
```

**Response** (201 Created):
```json
{
  "id": 2,
  "title": "Новый курс",
  "description": "Описание курса",
  "lessons": [],
  "created_at": "2024-01-02T10:00:00"
}
```

**Response** (400 Bad Request):
```json
{"error": "Title is required"}
```

---

### 4. Добавить урок в курс

```http
POST /api/add_lesson
```

**Описание**: Добавить новый урок к курсу

**Request Body**:
```json
{
  "course_id": 1,
  "title": "Название урока",
  "video_url": "https://youtu.be/jNQXAC9IVRw",
  "description": "Описание урока (опционально)"
}
```

**Поддерживаемые форматы YouTube URL**:
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://www.youtube.com/watch?v=VIDEO_ID&t=10s`
- `https://www.youtube.com/embed/VIDEO_ID`

**Response** (201 Created):
```json
{
  "id": 5,
  "title": "Название урока",
  "video_url": "https://www.youtube.com/embed/jNQXAC9IVRw",
  "description": "Описание урока",
  "created_at": "2024-01-02T10:00:00"
}
```

**Response** (404 Not Found):
```json
{"error": "Course not found"}
```

**Response** (400 Bad Request):
```json
{"error": "course_id, title, and video_url are required"}
```

---

### 5. Удалить урок

```http
POST /api/delete_lesson
```

**Описание**: Удалить урок из курса

**Request Body**:
```json
{
  "course_id": 1,
  "lesson_id": 5
}
```

**Response** (200 OK):
```json
{"success": true}
```

**Response** (404 Not Found):
```json
{"error": "Lesson not found"}
```

**Response** (400 Bad Request):
```json
{"error": "course_id and lesson_id are required"}
```

---

### 6. Удалить курс

```http
POST /api/delete_course
```

**Описание**: Удалить курс (удалятся все уроки)

**Request Body**:
```json
{
  "course_id": 1
}
```

**Response** (200 OK):
```json
{"success": true}
```

**Response** (404 Not Found):
```json
{"error": "Course not found"}
```

**Response** (400 Bad Request):
```json
{"error": "course_id is required"}
```

---

### 7. Проверить админа

```http
GET /api/check_admin/<user_id>
```

**Описание**: Проверить, является ли пользователь админом

**Parameters**:
- `user_id` (string) - Telegram ID пользователя

**Response** (200 OK):
```json
{"is_admin": true}
```

или

```json
{"is_admin": false}
```

---

## 🧪 Примеры использования

### cURL

**Получить все курсы**:
```bash
curl http://localhost:5000/api/courses
```

**Добавить курс**:
```bash
curl -X POST http://localhost:5000/api/add_course \
  -H "Content-Type: application/json" \
  -d '{"title": "My Course", "description": "My first course"}'
```

**Добавить урок**:
```bash
curl -X POST http://localhost:5000/api/add_lesson \
  -H "Content-Type: application/json" \
  -d '{
    "course_id": 1,
    "title": "Lesson 1",
    "video_url": "https://youtu.be/jNQXAC9IVRw",
    "description": "First lesson"
  }'
```

**Удалить урок**:
```bash
curl -X POST http://localhost:5000/api/delete_lesson \
  -H "Content-Type: application/json" \
  -d '{"course_id": 1, "lesson_id": 1}'
```

### JavaScript/Fetch

**Получить курсы**:
```javascript
fetch('http://localhost:5000/api/courses')
  .then(res => res.json())
  .then(courses => console.log(courses));
```

**Добавить курс**:
```javascript
fetch('http://localhost:5000/api/add_course', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    title: 'My Course',
    description: 'My first course'
  })
})
.then(res => res.json())
.then(course => console.log(course));
```

### Python/Requests

**Получить курсы**:
```python
import requests

response = requests.get('http://localhost:5000/api/courses')
courses = response.json()
print(courses)
```

**Добавить курс**:
```python
import requests

data = {
    'title': 'My Course',
    'description': 'My first course'
}

response = requests.post('http://localhost:5000/api/add_course', json=data)
course = response.json()
print(course)
```

---

## ⚠️ HTTP Status Codes

| Код | Значение |
|-----|----------|
| 200 | OK - Успешный запрос |
| 201 | Created - Успешно создано |
| 400 | Bad Request - Неправильный запрос |
| 404 | Not Found - Не найдено |
| 500 | Server Error - Ошибка сервера |

---

## 🔒 CORS

API поддерживает CORS для запросов с других доменов.

Разрешены:
- GET запросы
- POST запросы
- JSON content-type

---

## 📝 Структура данных

### Course Object

```json
{
  "id": 1,
  "title": "string",
  "description": "string",
  "lessons": [array of Lesson],
  "created_at": "ISO 8601 datetime"
}
```

### Lesson Object

```json
{
  "id": 1,
  "title": "string",
  "video_url": "string",
  "description": "string",
  "created_at": "ISO 8601 datetime"
}
```

---

## 🛡️ Безопасность

- API использует JSON для передачи данных
- Все данные валидируются на сервере
- HTML теги экранируются для защиты от XSS
- CORS защищает от cross-domain атак

---

## 📱 Mini App Integration

API полностью интегрирован с Telegram WebApp API:
- Поддерживает Telegram WebApp context
- Проверяет Telegram ID пользователя
- Определяет администраторов по Telegram ID

---

## 💾 Data Persistence

Все данные сохраняются в `courses_data.json`:
- Автоматической сохраняется при каждом изменении
- Загружается при запуске сервера
- Структурирована как единый JSON файл

---

**Документация актуальна на версию 1.0.0**
