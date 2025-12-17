# RESTAURANT_ORDERING_SYTEM/asgi.py
import os
from django.core.asgi import get_asgi_application
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "RESTAURANT_ORDERING_SYTEM.settings")
application = get_asgi_application()
