import os
from pathlib import Path

import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent

# En Railway monta un Volume en /data y pon DATA_DIR=/data (si no, las fotos se pierden al redeploy)
DATA_DIR = Path(os.environ.get("DATA_DIR", BASE_DIR / "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
MEDIA_DIR = DATA_DIR / "fotos"
MEDIA_DIR.mkdir(parents=True, exist_ok=True)

SECRET_KEY = os.environ.get("SECRET_KEY", "dev-insegura-cambiame")
DEBUG = os.environ.get("DEBUG", "0") == "1"

extra_hosts = [h.strip() for h in os.environ.get("ALLOWED_HOSTS", "").split(",") if h.strip()]
railway_domain = os.environ.get("RAILWAY_PUBLIC_DOMAIN", "")
if railway_domain:
    extra_hosts.append(railway_domain)

ALLOWED_HOSTS = ["localhost", "127.0.0.1", ".up.railway.app", *extra_hosts]
CSRF_TRUSTED_ORIGINS = ["https://*.up.railway.app", *[f"https://{h}" for h in extra_hosts]]
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

INSTALLED_APPS = ["fotos"]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": ["django.template.context_processors.request"]},
    }
]

DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{DATA_DIR / 'db.sqlite3'}", conn_max_age=60
    )
}
if DATABASES["default"]["ENGINE"].endswith("sqlite3"):
    DATABASES["default"]["OPTIONS"] = {"timeout": 20}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LANGUAGE_CODE = "es-mx"
TIME_ZONE = "America/Mexico_City"
USE_TZ = True

# Evento
EVENT_SLUG = os.environ.get("EVENT_SLUG", "fiesta")
EVENT_TITLE = os.environ.get("EVENT_TITLE", "Abril's Graduation")
GALLERY_KEY = os.environ.get("GALLERY_KEY", "")
MAX_UPLOAD_MB = int(os.environ.get("MAX_UPLOAD_MB", "30"))
