# Используем образ Python от Microsoft (более стабильная загрузка)
FROM mcr.microsoft.com/azure-functions/python:4-python3.11-core-tools

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем зависимости
COPY requirements.txt .

# Устанавливаем зависимости Python
RUN pip install --no-cache-dir -r requirements.txt

# Копируем всё приложение
COPY . .

# Открываем порт
EXPOSE 5000

# Команда для запуска (используем python напрямую)
CMD ["python", "app.py"]