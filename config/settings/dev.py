from .base import *
from pathlib import Path

# Ensure BASE_DIR is defined
BASE_DIR = Path(__file__).resolve().parent.parent.parent

DEBUG = True
ALLOWED_HOSTS = ['*']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Required for Django Debug Toolbar
INTERNAL_IPS = ['127.0.0.1']
