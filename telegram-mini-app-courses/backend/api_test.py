#!/usr/bin/env python3
"""
Скрипт для тестирования API приложения
Позволяет быстро проверить, что API работает
"""

import requests
import json

API_BASE = 'http://localhost:5000'

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def test_get_courses():
    """Тестируем получение курсов"""
    print_header("📚 Тест 1: Получение списка курсов")
    try:
        response = requests.get(f'{API_BASE}/api/courses')
        print(f"Status: {response.status_code}")
        courses = response.json()
        print(f"Найдено {len(courses)} курсов")
        for course in courses:
            print(f"  - {course['title']} ({len(course.get('lessons', []))} уроков)")
        return True
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def test_add_course():
    """Тестируем добавление курса"""
    print_header("➕ Тест 2: Добавление курса")
    try:
        data = {
            'title': 'Тестовый Курс',
            'description': 'Это тестовый курс для проверки API'
        }
        response = requests.post(f'{API_BASE}/api/add_course', json=data)
        print(f"Status: {response.status_code}")
        if response.status_code == 201:
            course = response.json()
            print(f"✅ Курс добавлен: ID={course['id']}, Title={course['title']}")
            return course['id']
        else:
            print(f"❌ Ошибка: {response.json()}")
            return None
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return None

def test_add_lesson(course_id):
    """Тестируем добавление урока"""
    print_header("➕ Тест 3: Добавление урока")
    try:
        data = {
            'course_id': course_id,
            'title': 'Тестовый Урок',
            'video_url': 'https://youtu.be/jNQXAC9IVRw',
            'description': 'Тестовый урок для проверки'
        }
        response = requests.post(f'{API_BASE}/api/add_lesson', json=data)
        print(f"Status: {response.status_code}")
        if response.status_code == 201:
            lesson = response.json()
            print(f"✅ Урок добавлен: ID={lesson['id']}, Title={lesson['title']}")
            return lesson['id']
        else:
            print(f"❌ Ошибка: {response.json()}")
            return None
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return None

def test_get_course(course_id):
    """Тестируем получение конкретного курса"""
    print_header("📖 Тест 4: Получение конкретного курса")
    try:
        response = requests.get(f'{API_BASE}/api/course/{course_id}')
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            course = response.json()
            print(f"✅ Курс найден: {course['title']}")
            print(f"   Уроков: {len(course.get('lessons', []))}")
            return True
        else:
            print(f"❌ Ошибка: {response.json()}")
            return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def test_delete_lesson(course_id, lesson_id):
    """Тестируем удаление урока"""
    print_header("🗑️  Тест 5: Удаление урока")
    try:
        data = {
            'course_id': course_id,
            'lesson_id': lesson_id
        }
        response = requests.post(f'{API_BASE}/api/delete_lesson', json=data)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"✅ Урок удален успешно")
            return True
        else:
            print(f"❌ Ошибка: {response.json()}")
            return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def test_delete_course(course_id):
    """Тестируем удаление курса"""
    print_header("🗑️  Тест 6: Удаление курса")
    try:
        data = {'course_id': course_id}
        response = requests.post(f'{API_BASE}/api/delete_course', json=data)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"✅ Курс удален успешно")
            return True
        else:
            print(f"❌ Ошибка: {response.json()}")
            return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def test_check_admin():
    """Тестируем проверку админа"""
    print_header("🔐 Тест 7: Проверка админа")
    try:
        response = requests.get(f'{API_BASE}/api/check_admin/123456789')
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"✅ Is Admin: {data['is_admin']}")
        return True
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("   🚀 ТЕСТИРОВАНИЕ API ПРИЛОЖЕНИЯ")
    print("="*60)
    print(f"\n📌 Тестируем: {API_BASE}")
    print("\n⚠️  ВАЖНО: Убедитесь, что Flask сервер запущен!")
    print("   Запустите в другом терминале: python app.py\n")

    # Проверяем соединение
    try:
        response = requests.get(f'{API_BASE}/api/courses', timeout=2)
        print("✅ Сервер доступен\n")
    except requests.exceptions.ConnectionError:
        print("❌ ОШИБКА: Не удается подключиться к серверу!")
        print(f"   Убедитесь, что Flask запущен на {API_BASE}")
        return

    # Запускаем тесты
    results = []
    
    # Тест 1: Получить курсы
    results.append(("Получение курсов", test_get_courses()))
    
    # Тест 2: Добавить курс
    course_id = test_add_course()
    results.append(("Добавление курса", course_id is not None))
    
    if course_id:
        # Тест 3: Добавить урок
        lesson_id = test_add_lesson(course_id)
        results.append(("Добавление урока", lesson_id is not None))
        
        # Тест 4: Получить курс
        results.append(("Получение курса", test_get_course(course_id)))
        
        # Тест 5: Удалить урок
        if lesson_id:
            results.append(("Удаление урока", test_delete_lesson(course_id, lesson_id)))
        
        # Тест 6: Удалить курс
        results.append(("Удаление курса", test_delete_course(course_id)))
    
    # Тест 7: Проверка админа
    results.append(("Проверка админа", test_check_admin()))
    
    # Итоги
    print_header("📊 ИТОГОВЫЙ РЕЗУЛЬТАТ")
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    total = len(results)
    passed = sum(1 for _, r in results if r)
    
    print(f"\nВсего: {passed}/{total} тестов пройдено")
    
    if passed == total:
        print("\n🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ! Приложение работает корректно!")
    else:
        print(f"\n⚠️  {total - passed} тестов не пройдено")
    
    print("="*60 + "\n")

if __name__ == '__main__':
    main()
