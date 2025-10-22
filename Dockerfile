FROM python:3.10-slim

WORKDIR /app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

# Копирование requirements и установка Python зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Установка Playwright browsers
RUN playwright install chromium
RUN playwright install-deps

# Копирование исходного кода
COPY . .

# Создание директории для отчетов
RUN mkdir -p /app/allure-results /app/test-results

# Команда запуска тестов
CMD ["sh", "-c", "python -m pytest --alluredir=./allure-results && allure generate ./allure-results -o ./allure-report --clean"]