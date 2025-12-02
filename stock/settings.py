from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "dummy-secret-key-ms2-stock"
DEBUG = True

ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
    "rest_framework",
    "inventory",
]

MIDDLEWARE = []

ROOT_URLCONF = "stock.urls"

TEMPLATES = []

WSGI_APPLICATION = "stock.wsgi.application"

# --- PostgreSQL: Database per Service (ASR) ---
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("STOCK_DB_NAME", "stock_db"),
        "USER": os.getenv("STOCK_DB_USER", "stock_user"),
        "PASSWORD": os.getenv("STOCK_DB_PASSWORD", "stock_password"),
        "HOST": os.getenv("STOCK_DB_HOST", "localhost"),
        "PORT": os.getenv("STOCK_DB_PORT", "5432"),
    }
}

STATIC_URL = "/static/"

REST_FRAMEWORK = {
    "UNAUTHENTICATED_USER": None,
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": [],
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
}

