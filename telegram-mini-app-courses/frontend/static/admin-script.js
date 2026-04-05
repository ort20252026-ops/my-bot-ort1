// ============ АДМИН ПАНЕЛЬ ЛОГИКА ============

// Определяем API_BASE автоматически
const API_BASE = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
    ? 'http://localhost:5000'
    : window.location.origin;

// DOM элементы админ панели
const courseTitle = document.getElementById('courseTitle');
const courseDesc = document.getElementById('courseDesc');
const addCourseBtn = document.getElementById('addCourseBtn');
const adminCoursesList = document.getElementById('adminCoursesList');
const backToApp = document.getElementById('backToApp');

let adminCourses = [];

// ============ ИНИЦИАЛИЗАЦИЯ АДМИН ПАНЕЛИ ============
document.addEventListener('DOMContentLoaded', function() {
    initialzeAdminPanel();
});

function initialzeAdminPanel() {
    loadAdminCourses();
    setupAdminEventListeners();
}

// ============ ЗАГРУЗКА КУРСОВ ДЛЯ АДМИНА ============
async function loadAdminCourses() {
    try {
        const response = await fetch(`${API_BASE}/api/courses`);
        adminCourses = await response.json();
        renderAdminCourses();
    } catch (error) {
        console.error('Error loading courses:', error);
        adminCoursesList.innerHTML = '<p class="error-message">Ошибка загрузки курсов. Проверьте сервер.</p>';
    }
}

// ============ ОТРИСОВКА КУРСОВ В АДМИНКЕ ============
function renderAdminCourses() {
    adminCoursesList.innerHTML = '';
    
    if (adminCourses.length === 0) {
        adminCoursesList.innerHTML = '<p class="loading">Курсов нет. Добавьте первый курс!</p>';
        return;
    }
    
    adminCourses.forEach(course => {
        const courseElement = createAdminCourseElement(course);
        adminCoursesList.appendChild(courseElement);
    });
}

// ============ СОЗДАНИЕ ЭЛЕМЕНТА КУРСА В АДМИНКЕ ============
function createAdminCourseElement(course) {
    const template = document.getElementById('adminCourseTemplate');
    const clone = template.content.cloneNode(true);
    
    const courseCard = clone.querySelector('.admin-course-card');
    const courseTitle = clone.querySelector('.admin-course-title');
    const lessonsList = clone.querySelector('.admin-lessons-list');
    const deleteBtn = clone.querySelector('.delete-course-btn');
    const lessonTitleInput = clone.querySelector('.lesson-title-input');
    const lessonVideoInput = clone.querySelector('.lesson-video-url-input');
    const lessonDescInput = clone.querySelector('.lesson-desc-input');
    const addLessonBtn = clone.querySelector('.add-lesson-btn');
    
    courseTitle.textContent = course.title;
    
    // Отрисовка уроков
    if (course.lessons && course.lessons.length > 0) {
        renderAdminLessons(lessonsList, course);
    } else {
        lessonsList.innerHTML = '<p class="loading">По этому курсу еще нет уроков</p>';
    }
    
    // Обработчики событий
    deleteBtn.addEventListener('click', () => deleteCourse(course.id));
    
    addLessonBtn.addEventListener('click', () => {
        const title = lessonTitleInput.value.trim();
        const videoUrl = lessonVideoInput.value.trim();
        const description = lessonDescInput.value.trim();
        
        if (!title || !videoUrl) {
            showAdminMessage('Заполните название и ссылку на видео!', 'error');
            return;
        }
        
        addLesson(course.id, title, videoUrl, description);
        lessonTitleInput.value = '';
        lessonVideoInput.value = '';
        lessonDescInput.value = '';
    });
    
    return clone;
}

// ============ ОТРИСОВКА УРОКОВ В АДМИНКЕ ============
function renderAdminLessons(container, course) {
    container.innerHTML = '';
    
    if (!course.lessons || course.lessons.length === 0) {
        return;
    }
    
    course.lessons.forEach(lesson => {
        const lessonElement = document.createElement('div');
        lessonElement.className = 'admin-lesson-item';
        
        lessonElement.innerHTML = `
            <span class="admin-lesson-title">${escapeHtml(lesson.title)}</span>
            <button class="delete-lesson-btn">🗑️ Удалить</button>
        `;
        
        const deleteBtn = lessonElement.querySelector('.delete-lesson-btn');
        deleteBtn.addEventListener('click', () => deleteLesson(course.id, lesson.id));
        
        container.appendChild(lessonElement);
    });
}

// ============ ДОБАВЛЕНИЕ КУРСА ============
async function addCourse() {
    const title = courseTitle.value.trim();
    const description = courseDesc.value.trim();
    
    if (!title) {
        showAdminMessage('Введите название курса!', 'error');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/api/add_course`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                title: title,
                description: description
            })
        });
        
        if (response.ok) {
            showAdminMessage('✅ Курс добавлен успешно!', 'success');
            courseTitle.value = '';
            courseDesc.value = '';
            loadAdminCourses();
        } else {
            showAdminMessage('❌ Ошибка при добавлении курса', 'error');
        }
    } catch (error) {
        console.error('Error adding course:', error);
        showAdminMessage('❌ Ошибка сервера', 'error');
    }
}

// ============ ДОБАВЛЕНИЕ УРОКА ============
async function addLesson(courseId, title, videoUrl, description) {
    try {
        const response = await fetch(`${API_BASE}/api/add_lesson`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                course_id: courseId,
                title: title,
                video_url: videoUrl,
                description: description
            })
        });
        
        if (response.ok) {
            showAdminMessage('✅ Урок добавлен успешно!', 'success');
            loadAdminCourses();
        } else {
            const data = await response.json();
            showAdminMessage(`❌ ${data.error || 'Ошибка при добавлении урока'}`, 'error');
        }
    } catch (error) {
        console.error('Error adding lesson:', error);
        showAdminMessage('❌ Ошибка сервера', 'error');
    }
}

// ============ УДАЛЕНИЕ УРОКА ============
async function deleteLesson(courseId, lessonId) {
    if (!confirm('Вы уверены? Урок будет удален навсегда.')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/api/delete_lesson`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                course_id: courseId,
                lesson_id: lessonId
            })
        });
        
        if (response.ok) {
            showAdminMessage('✅ Урок удален!', 'success');
            loadAdminCourses();
        } else {
            showAdminMessage('❌ Ошибка при удалении урока', 'error');
        }
    } catch (error) {
        console.error('Error deleting lesson:', error);
        showAdminMessage('❌ Ошибка сервера', 'error');
    }
}

// ============ УДАЛЕНИЕ КУРСА ============
async function deleteCourse(courseId) {
    if (!confirm('Вы уверены? Курс и все его уроки будут удалены навсегда.')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/api/delete_course`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                course_id: courseId
            })
        });
        
        if (response.ok) {
            showAdminMessage('✅ Курс удален!', 'success');
            loadAdminCourses();
        } else {
            showAdminMessage('❌ Ошибка при удалении курса', 'error');
        }
    } catch (error) {
        console.error('Error deleting course:', error);
        showAdminMessage('❌ Ошибка сервера', 'error');
    }
}

// ============ ОБРАБОТЧИКИ СОБЫТИЙ ============
function setupAdminEventListeners() {
    addCourseBtn.addEventListener('click', addCourse);
    backToApp.addEventListener('click', () => {
        window.location.href = '/';
    });
    
    // Возможность добавить курс по Enter
    courseTitle.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            addCourse();
        }
    });
}

// ============ ПОКАЗ СООБЩЕНИЙ ============
function showAdminMessage(message, type) {
    const messageDiv = document.createElement('div');
    messageDiv.className = type === 'error' ? 'error-message' : 'success-message';
    messageDiv.textContent = message;
    
    const adminSection = document.querySelector('.admin-section');
    adminSection.insertBefore(messageDiv, adminSection.firstChild);
    
    setTimeout(() => {
        messageDiv.remove();
    }, 3000);
}

// ============ УТИЛИТЫ ============
function escapeHtml(text) {
    if (!text) return '';
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}
