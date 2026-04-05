from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__, template_folder='../frontend', static_folder='../frontend/static')
CORS(app)

# Пути к файлам
DATA_FILE = os.path.join(os.path.dirname(__file__), 'courses_data.json')
BOT_TOKEN = os.environ.get('BOT_TOKEN', '8072237017:AAHKxLznmEVzKy0YU8HVJbPSnUZg8zDydJU')
ADMIN_ID = os.environ.get('ADMIN_ID', '123456789')  # Замени на свой Telegram ID

# Структура данных по умолчанию
DEFAULT_DATA = {
    'courses': [],
    'next_course_id': 1,
    'next_lesson_id': 1
}

def load_data():
    """Загрузить данные из JSON"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return DEFAULT_DATA.copy()
    return DEFAULT_DATA.copy()

def save_data(data):
    """Сохранить данные в JSON"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ============ ГЛАВНАЯ СТРАНИЦА ============
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

# ============ API - ПОЛУЧЕНИЕ ДАННЫХ ============
@app.route('/api/courses', methods=['GET'])
def get_courses():
    """Получить все курсы"""
    data = load_data()
    return jsonify(data['courses'])

@app.route('/api/course/<int:course_id>', methods=['GET'])
def get_course(course_id):
    """Получить конкретный курс"""
    data = load_data()
    course = next((c for c in data['courses'] if c['id'] == course_id), None)
    if course:
        return jsonify(course)
    return jsonify({'error': 'Course not found'}), 404

# ============ API - ДОБАВЛЕНИЕ ДАННЫХ ============
@app.route('/api/add_course', methods=['POST'])
def add_course():
    """Добавить новый курс"""
    data = request.json
    
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    
    all_data = load_data()
    
    new_course = {
        'id': all_data['next_course_id'],
        'title': data['title'],
        'description': data.get('description', ''),
        'lessons': [],
        'created_at': datetime.now().isoformat()
    }
    
    all_data['courses'].append(new_course)
    all_data['next_course_id'] += 1
    save_data(all_data)
    
    return jsonify(new_course), 201

@app.route('/api/add_lesson', methods=['POST'])
def add_lesson():
    """Добавить урок в курс"""
    data = request.json
    
    if not data or 'course_id' not in data or 'title' not in data or 'video_url' not in data:
        return jsonify({'error': 'course_id, title, and video_url are required'}), 400
    
    all_data = load_data()
    course = next((c for c in all_data['courses'] if c['id'] == data['course_id']), None)
    
    if not course:
        return jsonify({'error': 'Course not found'}), 404
    
    # Обработка YouTube URL
    video_url = data['video_url']
    # Преобразуем короткие URL в iframe-совместимые
    if 'youtu.be' in video_url:
        video_id = video_url.split('youtu.be/')[-1].split('?')[0]
        video_url = f'https://www.youtube.com/embed/{video_id}'
    elif 'youtube.com/watch' in video_url:
        video_id = video_url.split('v=')[-1].split('&')[0]
        video_url = f'https://www.youtube.com/embed/{video_id}'
    
    new_lesson = {
        'id': all_data['next_lesson_id'],
        'title': data['title'],
        'video_url': video_url,
        'description': data.get('description', ''),
        'created_at': datetime.now().isoformat()
    }
    
    course['lessons'].append(new_lesson)
    all_data['next_lesson_id'] += 1
    save_data(all_data)
    
    return jsonify(new_lesson), 201

# ============ API - УДАЛЕНИЕ ДАННЫХ ============
@app.route('/api/delete_lesson', methods=['POST'])
def delete_lesson():
    """Удалить урок"""
    data = request.json
    
    if not data or 'course_id' not in data or 'lesson_id' not in data:
        return jsonify({'error': 'course_id and lesson_id are required'}), 400
    
    all_data = load_data()
    course = next((c for c in all_data['courses'] if c['id'] == data['course_id']), None)
    
    if not course:
        return jsonify({'error': 'Course not found'}), 404
    
    lesson = next((l for l in course['lessons'] if l['id'] == data['lesson_id']), None)
    if not lesson:
        return jsonify({'error': 'Lesson not found'}), 404
    
    course['lessons'].remove(lesson)
    save_data(all_data)
    
    return jsonify({'success': True}), 200

@app.route('/api/delete_course', methods=['POST'])
def delete_course():
    """Удалить курс"""
    data = request.json
    
    if not data or 'course_id' not in data:
        return jsonify({'error': 'course_id is required'}), 400
    
    all_data = load_data()
    course = next((c for c in all_data['courses'] if c['id'] == data['course_id']), None)
    
    if not course:
        return jsonify({'error': 'Course not found'}), 404
    
    all_data['courses'].remove(course)
    save_data(all_data)
    
    return jsonify({'success': True}), 200

# ============ API - ПРОВЕРКА АДМИНА ============
@app.route('/api/check_admin/<user_id>', methods=['GET'])
def check_admin(user_id):
    """Проверить, является ли пользователь админом"""
    is_admin = user_id == ADMIN_ID
    return jsonify({'is_admin': is_admin})

if __name__ == '__main__':
    # Инициализируем данные если файла нет
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
    
    # Получаем порт из переменной окружения (для Render)
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    # Запуск приложения
    app.run(debug=debug, host='0.0.0.0', port=port)
