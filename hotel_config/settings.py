# Импортируем Path для работы с путями файловой системы
from pathlib import Path
# Импортируем config для чтения переменных окружения из файла .env
from decouple import config

# Базовая директория проекта (папка, где лежит manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent

# Секретный ключ (берется из .env, для разработки есть запасной)
SECRET_KEY = config("SECRET_KEY", default="django-insecure-change-me")
# Режим отладки (True — показывает ошибки на экране)
DEBUG = config("DEBUG", cast=bool, default=True)
# Список разрешенных хостов (звездочка разрешает всем)
ALLOWED_HOSTS = ["*"]

# Подключенные приложения
INSTALLED_APPS = [
    "django.contrib.admin",          # Админ-панель
    "django.contrib.auth",           # Система авторизации (пользователи, пароли)
    "django.contrib.contenttypes",   # Фреймворк типов контента
    "django.contrib.sessions",       # Сессии (куки)
    "django.contrib.messages",       # Всплывающие сообщения
    "django.contrib.staticfiles",    # Статические файлы (CSS, JS)
    "core",                          # Наше собственное приложение
]

# Промежуточные слои (Middleware) для обработки запросов и ответов
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",              # Безопасность
    "django.contrib.sessions.middleware.SessionMiddleware",       # Сессии
    "django.middleware.common.CommonMiddleware",                  # Общие правила (слэши в URL)
    "django.middleware.csrf.CsrfViewMiddleware",                  # Защита от CSRF-атак
    "django.contrib.auth.middleware.AuthenticationMiddleware",    # Авторизация
    "django.contrib.messages.middleware.MessageMiddleware",       # Сообщения
    "django.middleware.clickjacking.XFrameOptionsMiddleware",     # Защита от кликджекинга
]

# Файл с основными маршрутами
ROOT_URLCONF = "hotel_config.urls"

# Настройки шаблонов (HTML-файлов)
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Указываем папку templates в корне проекта
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Настройки WSGI (для запуска на сервере)
WSGI_APPLICATION = "hotel_config.wsgi.application"

# ==============================================================================
# НАСТРОЙКА БАЗЫ ДАННЫХ
# Если в .env указан DB_HOST (например, для Docker), используем PostgreSQL.
# Если DB_HOST нет (локальный запуск), используем SQLite.
# ==============================================================================
if config("DB_HOST", default=None):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": config("DB_NAME"),
            "USER": config("DB_USER"),
            "PASSWORD": config("DB_PASSWORD"),
            "HOST": config("DB_HOST"),
            "PORT": config("DB_PORT", default="5432"),
        }
    }
else:
    # Локальная SQLite база (создастся автоматически)
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

# Алгоритм шифрования паролей (PBKDF2 с солью)
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
]

# Валидаторы паролей (чтобы не ставили слишком простые пароли)
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Язык интерфейса и часовой пояс
LANGUAGE_CODE = "ru-ru"
TIME_ZONE = "Europe/Moscow"
USE_I18N = True
USE_TZ = True

# Путь для статических файлов (CSS, JS)
STATIC_URL = "static/"
# Путь для медиафайлов (загруженные фото)
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

# Тип автоинкрементного поля по умолчанию
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Куда перенаправлять при попытке зайти на закрытую страницу
LOGIN_URL = "login"
# Куда перенаправлять после успешного входа
LOGIN_REDIRECT_URL = "room_list"
# Куда перенаправлять после выхода
LOGOUT_REDIRECT_URL = "room_list"