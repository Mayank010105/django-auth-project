"""
auth_app/urls.py

URL routing for the auth_app.

HOW URL ROUTING WORKS:
    Browser visits URL  →  Django checks this list top-to-bottom  →
    Finds matching pattern  →  Calls the linked view function  →  Returns HTML

FORMAT:
    path('url/path/', view_function, name='url_name')
    
    - 'url/path/'   : The URL the user visits (e.g. /login/)
    - view_function : The function in views.py to call
    - name='...'    : A nickname we use in code/templates with redirect() and {% url %}
"""

from django.urls import path
from . import views   # Import all view functions from views.py

urlpatterns = [

    # ── Home: redirect to login page ──────────────────────────────────────────
    path('', views.login_view, name='home'),

    # ── Registration page ──────────────────────────────────────────────────────
    # URL: http://127.0.0.1:8000/register/
    path('register/', views.register_view, name='register'),

    # ── Login success redirect (shows login page with success message) ─────────
    # URL: http://127.0.0.1:8000/register/success/
    path('register/success/', views.register_success_view, name='login_with_message'),

    # ── Login page ─────────────────────────────────────────────────────────────
    # URL: http://127.0.0.1:8000/login/
    path('login/', views.login_view, name='login'),

    # ── Dashboard (protected) ──────────────────────────────────────────────────
    # URL: http://127.0.0.1:8000/dashboard/
    path('dashboard/', views.dashboard_view, name='dashboard'),

    # ── Logout ─────────────────────────────────────────────────────────────────
    # URL: http://127.0.0.1:8000/logout/
    path('logout/', views.logout_view, name='logout'),
]
