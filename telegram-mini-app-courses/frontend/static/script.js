// ============ TELEGRAM WEB APP API ============
let tg = window.Telegram.WebApp;

// Инициализация Telegram Mini App
function initTelegram() {
    tg.ready();
    tg.expand();
    tg.enableClosingConfirmation();
    
    // Получаем user_id (для проверки админа)
    if (tg.initDataUnsafe && tg.initDataUnsafe.user) {
        window.currentUserId = String(tg.initDataUnsafe.user.id);
    } else {
        window.currentUserId = 'guest';
    }
}

// ============ ГЛОБАЛЬНЫЕ ПЕРЕМЕННЫЕ ============
let currentCourse = null;
let currentLesson = null;
let allCourses = [];
let isAdmin = false;

// Определяем API_BASE автоматически
const API_BASE = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
    ? 'http://localhost:5000'
    : window.location.origin;

// ============ DOM ЭЛЕМЕНТЫ ============
const coursesView = document.getElementById('coursesView');
const courseView = document.getElementById('courseView');
const lessonView = document.getElementById('lessonView');

const coursesList = document.getElementById('coursesList');
const lessonsList = document.getElementById('lessonsList');
const courseTitle = document.getElementById('courseTitle');
const lessonTitle = document.getElementById('lessonTitle');
const videoPlayer = document.getElementById('videoPlayer');
const lessonDescription = document.getElementById('lessonDescription');

const adminBtn = document.getElementById('adminBtn');
const backFromCourse = document.getElementById('backFromCourse');
const backFromLesson = document.getElementById('backFromLesson');

const loadingCourses = document.getElementById('loadingCourses');

// ============ ИНИЦИАЛИЗАЦИЯ ============
document.addEventListener('DOMContentLoaded', function() {
    initTelegram();
    checkAdminStatus();
    loadCourses();
    setupEventListeners();
});

// ============ ПРОВЕРКА АДМИНА ============
async function checkAdminStatus() {
    try {
        const response = await fetch(`${API_BASE}/api/check_admin/${window.currentUserId}`);
        const data = await response.json();
        isAdmin = data.is_admin;
        
        if (isAdmin) {
            adminBtn.style.display = 'inline-block';
            adminBtn.addEventListener('click', goToAdmin);
        }
    } catch (error) {
        console.error('Error checking admin status:', error);
    }
}

// ============ ЗАГРУЗКА КУРСОВ ============
async function loadCourses() {
    try {
        const response = await fetch(`${API_BASE}/api/courses`);
        allCourses = await response.json();
        renderCourses();
        loadingCourses.style.display = 'none';
    } catch (error) {
        console.error('Error loading courses:', error);
        loadingCourses.innerHTML = '<p style="color: red;">Ошибка загрузки курсов. Проверьте, запущен ли сервер.</p>';
    }
}

// ============ ОТРИСОВКА КУРСОВ ============
function renderCourses() {
    coursesList.innerHTML = '';
    
    if (allCourses.length === 0) {
        coursesList.innerHTML = '<p class="loading">Курсы не найдены. Добавьте 🎓 первый курс!</p>';
        return;
    }
    
    allCourses.forEach(course => {
        const card = createCourseCard(course);
        coursesList.appendChild(card);
    });
}

// ============ СОЗДАНИЕ КАРТОЧКИ КУРСА ============
function createCourseCard(course) {
    const card = document.createElement('div');
    card.className = 'course-card';
    
    const lessonsCount = course.lessons ? course.lessons.length : 0;
    
    card.innerHTML = `
        <div class="course-card-header">
            <div style="flex: 1;">
                <h3 class="course-card-title">${escapeHtml(course.title)}</h3>
                ${course.description ? `<p class="course-card-desc">${escapeHtml(course.description)}</p>` : ''}
            </div>
        </div>
        <span class="course-card-lessons-count">📖 ${lessonsCount} урок${lessonsCount === 1 ? '' : 'ов'}</span>
    `;
    
    card.addEventListener('click', () => openCourse(course));
    
    return card;
}

// ============ ОТКРЫТЬ КУРС ============
function openCourse(course) {
    currentCourse = course;
    courseTitle.textContent = course.title;
    renderLessons();
    
    showView('courseView');
}

// ============ ОТРИСОВКА УРОКОВ ============
function renderLessons() {
    lessonsList.innerHTML = '';
    
    if (!currentCourse.lessons || currentCourse.lessons.length === 0) {
        lessonsList.innerHTML = '<p class="loading">Уроков нет. Скоро появятся! 📺</p>';
        return;
    }
    
    currentCourse.lessons.forEach(lesson => {
        const item = createLessonItem(lesson);
        lessonsList.appendChild(item);
    });
}

// ============ СОЗДАНИЕ ЭЛЕМЕНТА УРОКА ============
function createLessonItem(lesson) {
    const item = document.createElement('div');
    item.className = 'lesson-item';
    
    item.innerHTML = `
        <div>
            <div class="lesson-item-title">${escapeHtml(lesson.title)}</div>
            ${lesson.description ? `<div class="lesson-item-desc">${escapeHtml(lesson.description)}</div>` : ''}
        </div>
    `;
    
    item.addEventListener('click', () => openLesson(lesson));
    
    return item;
}

// ============ ОТКРЫТЬ УРОК ============
function openLesson(lesson) {
    currentLesson = lesson;
    lessonTitle.textContent = lesson.title;
    lessonDescription.textContent = lesson.description || 'Описание отсутствует';
    
    // Загружаем видео
    videoPlayer.src = lesson.video_url;
    
    showView('lessonView');
}

// ============ ПЕРЕКЛЮЧЕНИЕ VIEWS ============
function showView(viewName) {
    // Скрываем все views
    coursesView.classList.remove('active');
    courseView.classList.remove('active');
    lessonView.classList.remove('active');
    
    // Показываем нужный view
    switch(viewName) {
        case 'coursesView':
            coursesView.classList.add('active');
            break;
        case 'courseView':
            courseView.classList.add('active');
            break;
        case 'lessonView':
            lessonView.classList.add('active');
            break;
    }
}

// ============ ОБРАБОТЧИКИ СОБЫТИЙ ============
function setupEventListeners() {
    backFromCourse.addEventListener('click', () => showView('coursesView'));
    backFromLesson.addEventListener('click', () => showView('courseView'));
}

// ============ ПЕРЕХОД В АДМИНКУ ============
function goToAdmin() {
    window.location.href = '/admin';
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
