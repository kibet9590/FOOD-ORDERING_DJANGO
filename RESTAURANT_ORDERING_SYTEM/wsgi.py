# RESTAURANT_ORDERING_SYTEM /wsgi.py
import os
from django.core.wsgi import get_wsgi_application
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "RESTAURANT_ORDERING_SYTEM.settings")
application = get_wsgi_application()
