# foodorder_project/settings.py
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env (if present)
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

def env(key, default=""):
    return os.getenv(key, default)

SECRET_KEY = env("DJANGO_SECRET_KEY", "dev-secret-key-change-me")
DEBUG = env("DJANGO_DEBUG", "True") == "True"
ALLOWED_HOSTS = env("DJANGO_ALLOWED_HOSTS", "127.0.0.1 localhost").split()

# Application definition
INSTALLED_APPS = [
    # Django
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party
    "rest_framework",

    # Local apps (we will create these next)
    "accounts",
    "menu",
    "cart",
    "orders",
    "payments",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "RESTAURANT_ORDERING_SYTEM.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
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

WSGI_APPLICATION = "RESTAURANT_ORDERING_SYTEM.wsgi.application"
ASGI_APPLICATION = "RESTAURANT_ORDERING_SYTEM.asgi.application"

# Database: SQLite (simple & ready)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Password validation (keep defaults)
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Internationalization & timezone
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Africa/Nairobi"
USE_I18N = True
USE_TZ = True

# Static & media files
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Django REST Framework (basic)
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],
}
# ============================
# MPESA (SANDBOX)
# ============================

MPESA_CONSUMER_KEY = "AzaZVW1bkxaAKMRWTJNqc7cXMV57DI0qPjzPEdMzWt57kzRK"
MPESA_CONSUMER_SECRET = "FjRkKWFtoASGMfNb0VvjepEFja1dzj6jJ2AnGfdfquQjT6fzmPPO6WemN9959s1i"
MPESA_PASSKEY = "bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919"
MPESA_SHORTCODE = "174379"
MPESA_CALLBACK_URL = "https://your-ngrok-url.ngrok.io/mpesa/callback/"
MPESA_ENVIRONMENT = "sandbox"
SECURITY_CREDENTIAL = "Safaricom123!!"
INITIATOR_NAME = "testapi"
# MPESA / Daraja config from env
# MPESA_ENVIRONMENT = "sandbox"
# MPESA_CONSUMER_KEY = env("SoqMNzTYsPWbJcGHnUEGRAhqwlGpnYewQDkqkmWRjtpQUtAY", "")
# MPESA_CONSUMER_SECRET =env("z1xeQ99GJaGqVhENULOGMk98YZ0PsbxQ8UieO2jdZxgYxqRTi4T31GlGpa6GBi37", "")
# MPESA_SHORTCODE = env("174379", "")
# MPESA_PASSKEY = env("bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919", "")
# MPESA_ENV = ("MPESA_ENV", "sandbox")  # sandbox or production
# MPESA_CALLBACK_URL = ("MPESA_CALLBACK_URL", "https://yourdomain.com/payments/callback/")
# INITIATOR_NAME = "testapi"
# SECURITY_CREDENTIAL = ""
# B2C_SHORTCODE = "174379"
