"""
django_auth_project/urls.py

This is the ROOT URL configuration for the entire project.
It tells Django: "For any URL that comes in, look at auth_app/urls.py for the routing."

You don't need to touch this file.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),                      # Django admin panel
    path('', include('auth_app.urls')),                   # All other URLs → auth_app
]
