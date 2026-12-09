# Базовый образ Python
FROM python:3.12-slim

# Переменные окружения: отключаем создание .pyc файлов и включаем вывод логов в консоль
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Рабочая директория внутри контейнера
WORKDIR /app

# Устанавливаем системные библиотеки, необходимые для PostgreSQL
RUN apt-get update && apt-get install -y gcc libpq-dev && rm -rf /var/lib/apt/lists/*

# Копируем файл зависимостей и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь остальной код проекта
COPY . .

# Открываем порт 8000
EXPOSE 8000

# Команда запуска: применяем миграции и запускаем сервер gunicorn
CMD ["sh", "-c", "python manage.py migrate && gunicorn hotel_config.wsgi:application --bind 0.0.0.0:8000"]