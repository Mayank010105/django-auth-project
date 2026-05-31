"""
WSGI config for django_auth_project project.
Django uses this file to communicate with your web server.
You don't need to modify this file.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_auth_project.settings')
application = get_wsgi_application()
