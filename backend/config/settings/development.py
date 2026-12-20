"""
Development settings for Marina Stores.
"""

import environ

from .base import *

# Load environment variables from the PostgreSQL configuration file.
env = environ.Env(
    DEBUG=(bool, True),
)

ENV_FILE = BASE_DIR.parent / "infrastructure" / "docker" / "postgres" / ".env"
environ.Env.read_env(ENV_FILE)

# Development security settings
SECRET_KEY = env("DJANGO_SECRET_KEY")
DEBUG = env("DEBUG")
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver",]

# PostgreSQL 18 Docker database
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("POSTGRES_DB"),
        "USER": env("POSTGRES_USER"),
        "PASSWORD": env("POSTGRES_PASSWORD"),
        "HOST": "127.0.0.1",
        "PORT": "5433",
        "CONN_MAX_AGE": 60,
    }
}

# Frontend development server
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]
