# LMS Platform - Система управления обучением

LMS Platform - это REST API для системы управления обучением (Learning Management System), разработанная на Django и Django REST Framework. Платформа позволяет создавать курсы и уроки, управлять пользователями и предоставляет полный CRUD функционал для всех сущностей.

## 🚀 Технологии

- **Python 3.12**
- **Django 6.0.3**
- **Django REST Framework 3.17.1**
- **SQLite3** (база данных)
- **Pillow** (работа с изображениями)

## 📋 Функциональность

### Пользователи
- Кастомная модель пользователя с авторизацией по email
- Поля: телефон, город, аватарка
- Полный CRUD через API

### Курсы
- Название курса
- Превью (изображение)
- Описание
- Полный CRUD через ViewSet

### Уроки
- Название урока
- Описание
- Превью (изображение)
- Ссылка на видео
- Привязка к курсу (связь Many-to-One)
- Полный CRUD через Generic классы

## 🏗️ Структура проекта

```text
lms_platform/
├── lms_platform/          # Настройки проекта
├── users/                 # Приложение пользователей
│   ├── models.py          # Кастомная модель User
│   ├── serializers.py     # Сериализаторы
│   ├── views.py           # ViewSet для пользователей
│   └── admin.py           # Настройка админ-панели
├── materials/             # Приложение курсов и уроков
│   ├── models.py          # Модели Course и Lesson
│   ├── serializers.py     # Сериализаторы
│   ├── views.py           # ViewSet для курсов, Generic для уроков
│   └── admin.py           # Настройка админ-панели
├── static/                # Статические файлы
├── media/                 # Загруженные файлы
│   ├── avatars/          # Аватарки пользователей
│   ├── courses/          # Превью курсов
│   └── lessons/          # Превью уроков
├── manage.py             # Управляющий скрипт Django
├── requirements.txt      # Зависимости проекта
└── .gitignore            # Исключения Git
```


## 📦 Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/VicM34/lms_platform.git
cd lms_platform
```

2. Создание виртуального окружения

# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

3. Установка зависимостей
bash
pip install -r requirements.txt
4. Применение миграций
bash
python manage.py makemigrations
python manage.py migrate
5. Создание суперпользователя
bash
python manage.py createsuperuser
6. Запуск сервера
bash
python manage.py runserver
Сервер будет доступен по адресу: http://127.0.0.1:8000/

🔌 API Эндпоинты
Курсы (ViewSet)
Метод	URL	Описание
GET	/api/courses/	Получить список всех курсов
POST	/api/courses/	Создать новый курс
GET	/api/courses/{id}/	Получить детали курса
PUT	/api/courses/{id}/	Полностью обновить курс
PATCH	/api/courses/{id}/	Частично обновить курс
DELETE	/api/courses/{id}/	Удалить курс
Уроки (Generic)
Метод	URL	Описание
GET	/api/lessons/	Получить список всех уроков
POST	/api/lessons/	Создать новый урок
GET	/api/lessons/{id}/	Получить детали урока
PUT	/api/lessons/{id}/	Полностью обновить урок
PATCH	/api/lessons/{id}/	Частично обновить урок
DELETE	/api/lessons/{id}/	Удалить урок
Пользователи (дополнительное задание)
Метод	URL	Описание
GET	/api/users/	Получить список пользователей
POST	/api/users/	Создать пользователя
GET	/api/users/{id}/	Получить пользователя
PUT	/api/users/{id}/	Обновить пользователя
PATCH	/api/users/{id}/	Частично обновить пользователя
DELETE	/api/users/{id}/	Удалить пользователя
Админ-панель
URL	Описание
/admin/	Панель администратора Django