"""
auth_app/apps.py

Django requires this file to register the app.
You don't need to modify this file.
"""

from django.apps import AppConfig


class AuthAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'auth_app'
    verbose_name = 'Authentication App'
