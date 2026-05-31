"""
Django settings for django_auth_project project.

COMPLETE settings.py - No modifications needed for basic usage.
Oracle database is configured below using the credentials from the assignment.
"""

from pathlib import Path
import os

# ─────────────────────────────────────────────
# BASE DIRECTORY
# ─────────────────────────────────────────────
# Build paths inside the project like this: BASE_DIR / 'subdir'
BASE_DIR = Path(__file__).resolve().parent.parent


# ─────────────────────────────────────────────
# SECURITY
# ─────────────────────────────────────────────
# IMPORTANT: Keep this secret in production!
SECRET_KEY = 'django-insecure-change-this-key-in-production-use-env-variable'

# For development only — set to False in production
DEBUG = True

# Add your computer's IP here if accessing from another device
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '*']


# ─────────────────────────────────────────────
# INSTALLED APPS
# ─────────────────────────────────────────────
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'auth_app',  # Our custom app
]


# ─────────────────────────────────────────────
# MIDDLEWARE
# ─────────────────────────────────────────────
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',   # Required for sessions
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',              # Required for form security
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ─────────────────────────────────────────────
# URL CONFIGURATION
# ─────────────────────────────────────────────
ROOT_URLCONF = 'django_auth_project.urls'


# ─────────────────────────────────────────────
# TEMPLATES
# ─────────────────────────────────────────────
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Look for templates inside each app's 'templates' subfolder
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'django_auth_project.wsgi.application'


# ─────────────────────────────────────────────
# ORACLE DATABASE CONFIGURATION
# ─────────────────────────────────────────────
# Uses the python-oracledb (thin mode) — no Oracle Client installation needed!
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.oracle',   # Django's built-in Oracle backend
        'NAME': '140.238.254.50:1521/orclpdb',   # host:port/service_name format
        'USER': 'TESTUSER',
        'PASSWORD': 'TESTUSER',
        
    }
}


# ─────────────────────────────────────────────
# SESSION CONFIGURATION
# ─────────────────────────────────────────────
# Sessions are stored in the database by default.
# The session cookie expires when the browser is closed.
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 3600          # Session expires after 1 hour of inactivity
SESSION_EXPIRE_AT_BROWSER_CLOSE = True  # Also expire when browser closes


# ─────────────────────────────────────────────
# PASSWORD VALIDATION (Django built-in validators)
# ─────────────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
]


# ─────────────────────────────────────────────
# INTERNATIONALIZATION
# ─────────────────────────────────────────────
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# ─────────────────────────────────────────────
# STATIC FILES
# ─────────────────────────────────────────────
STATIC_URL = 'static/'


# ─────────────────────────────────────────────
# DEFAULT PRIMARY KEY TYPE
# ─────────────────────────────────────────────
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ─────────────────────────────────────────────
# LOGIN URL (used by @login_required decorator)
# ─────────────────────────────────────────────
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/dashboard/'
LOGOUT_REDIRECT_URL = '/login/'
