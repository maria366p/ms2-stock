FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Dependencias del sistema para PostgreSQL
RUN apt-get update && apt-get install -y build-essential libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Variables de entorno por defecto (las sobreescribes en AWS/Terraform)
ENV STOCK_DB_NAME=stock_db
ENV STOCK_DB_USER=stock_user
ENV STOCK_DB_PASSWORD=stock_password
ENV STOCK_DB_HOST=stock-db
ENV STOCK_DB_PORT=5432

EXPOSE 8000

CMD ["gunicorn", "stock.wsgi:application", "--bind", "0.0.0.0:8000"]
