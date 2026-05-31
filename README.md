# Django Oracle Authentication Project
## Task 1: User Authentication and Registration Module

A complete Django web application with user registration, login, and session management using Oracle Database.

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Technology Stack](#technology-stack)
3. [Folder Structure](#folder-structure)
4. [Setup Instructions](#setup-instructions) ← **Start Here**
5. [Running the Project](#running-the-project)
6. [How It Works](#how-it-works)
7. [Common Errors & Fixes](#common-errors--fixes)
8. [Git Submission](#git-submission)

---

## Project Overview

This project implements:
- **Registration Page** — Captures Employee Number, Full Name, Email, Password
- **Login Page** — Authenticates using Employee Number + Password against Oracle
- **Dashboard** — Protected page showing welcome message with FULL_NAME
- **Session Management** — All pages check for valid session before allowing access
- **PBKDF2 Password Hashing** — Passwords never stored as plain text

---

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Web Framework | Django 4.2 |
| Database | Oracle (via python-oracledb) |
| Password Hashing | PBKDF2-SHA256 (Django built-in) |
| Session Storage | Oracle Database (django_session table) |
| Frontend | HTML5, CSS3 (no external framework needed) |

---

## Folder Structure

```
django_auth_project/           ← Root folder (your project lives here)
│
├── manage.py                  ← Django's command-line tool
├── requirements.txt           ← Python packages to install
├── README.md                  ← This file
│
├── django_auth_project/       ← Project configuration
│   ├── __init__.py            ← CRITICAL: patches Oracle driver
│   ├── settings.py            ← All settings (database, apps, etc.)
│   ├── urls.py                ← Root URL routing
│   └── wsgi.py                ← Web server interface
│
└── auth_app/                  ← Our application
    ├── __init__.py            ← Marks folder as Python package
    ├── apps.py                ← App configuration
    ├── models.py              ← Python mirror of Oracle SYS_USERS table
    ├── forms.py               ← Registration and login form classes
    ├── views.py               ← All business logic (registration, login, etc.)
    ├── urls.py                ← App-level URL routing
    └── templates/
        └── auth_app/
            ├── login.html     ← Login page template
            ├── register.html  ← Registration page template
            └── dashboard.html ← Dashboard page template
```

---

## Setup Instructions

### Step 1 — Install Python

Download Python 3.11 from https://python.org/downloads/
During installation, **check "Add Python to PATH"**.

Verify installation:
```bash
python --version
```
Should output: `Python 3.11.x`

---

### Step 2 — Open VS Code Terminal

1. Open VS Code
2. Press `` Ctrl + ` `` (backtick key) to open terminal
3. Navigate to where you want your project:
```bash
cd C:\Users\YourName\Desktop
```

---

### Step 3 — Create Virtual Environment

A virtual environment isolates your project's packages from other Python projects.

```bash
python -m venv venv
```

Activate it (Windows):
```bash
venv\Scripts\activate
```

Your terminal prompt should now show `(venv)` at the start.

> ⚠️ **IMPORTANT**: Run this activation command every time you open a new terminal!

---

### Step 4 — Create Project Folder

```bash
mkdir django_auth_project
cd django_auth_project
```

---

### Step 5 — Install Required Packages

```bash
pip install Django==4.2.16
pip install oracledb==2.4.1
```

Or install all at once using requirements.txt:
```bash
pip install -r requirements.txt
```

Verify Django installed:
```bash
python -m django --version
```
Should output: `4.2.16`

---

### Step 6 — Copy All Project Files

Copy all the files from this project into your `django_auth_project/` folder.
The structure should match exactly what's shown in the Folder Structure above.

---

### Step 7 — Run Database Migrations

This creates the Django session table in Oracle (required for login sessions):

```bash
python manage.py migrate --run-syncdb
```

> 📝 **Note**: This only creates Django's internal tables (sessions, etc.).
> It does NOT touch your existing SYS_USERS table (models.py has `managed = False`).

---

## Running the Project

Start the development server:
```bash
python manage.py runserver
```

You should see:
```
Django version 4.2.16, using settings 'django_auth_project.settings'
Starting development server at http://127.0.0.1:8000/
```

Open your browser and visit:
- **Login**: http://127.0.0.1:8000/login/
- **Register**: http://127.0.0.1:8000/register/
- **Dashboard**: http://127.0.0.1:8000/dashboard/ (redirects to login if not logged in)

Press `Ctrl + C` in terminal to stop the server.

---

## How It Works

### Password Hashing (PBKDF2)

When a user registers:
```
Plain password: "MyPassword123"
        ↓
make_password("MyPassword123")
        ↓
Stored in DB: "pbkdf2_sha256$870000$randomSalt$hashedValue"
```

When a user logs in:
```
check_password("MyPassword123", stored_hash)
        ↓
Extracts salt from stored hash
        ↓
Hashes submitted password with same salt
        ↓
Compares → True (matches) or False (wrong password)
```

### Session Management

```
User logs in successfully
        ↓
request.session['user_id'] = user.user_id
        ↓
Django stores session in Oracle (django_session table)
        ↓
Browser receives session cookie
        ↓
On every page visit, Django loads session automatically
        ↓
is_logged_in() checks for 'user_id' in session
```

### URL Routing

```
Browser visits /login/
        ↓
django_auth_project/urls.py → includes auth_app/urls.py
        ↓
auth_app/urls.py → matches 'login/' → calls login_view()
        ↓
views.py → handles form, checks Oracle, creates session
        ↓
Returns rendered login.html or redirects to /dashboard/
```

---

## Common Errors & Fixes

### Error: `cx_Oracle not found` or `No module named 'cx_Oracle'`
**Fix**: The `__init__.py` in `django_auth_project/` patches this automatically.
Make sure that file exists and contains the cx_Oracle patch code.

---

### Error: `ORA-12170: TNS:Connect timeout` or connection refused
**Fix**:
1. Check your internet connection
2. Verify Oracle server is running at 140.238.254.50:1521
3. Check if your network blocks port 1521 (try from a different network/VPN)

---

### Error: `ORA-01017: invalid username/password`
**Fix**: Verify credentials in settings.py:
```python
'USER': 'TESTUSER',
'PASSWORD': 'TESTUSER',
```

---

### Error: `django.db.utils.DatabaseError: ORA-00942: table or view does not exist`
**Fix**: The SYS_USERS table doesn't exist or your user doesn't have access to it.
Contact your database administrator.

---

### Error: `Invalid CSRF token` (403 Forbidden)
**Fix**: Make sure every form template has `{% csrf_token %}` inside the `<form>` tag.

---

### Error: `This site can't be reached` in browser
**Fix**: Make sure your server is running (`python manage.py runserver`)
and visit `http://127.0.0.1:8000/` (not https://).

---

### Error: `ModuleNotFoundError: No module named 'django'`
**Fix**: You forgot to activate the virtual environment:
```bash
venv\Scripts\activate
```

---

### Error: `OperationalError: no such table: django_session`
**Fix**: Run migrations:
```bash
python manage.py migrate
```

---

### Error: `DisallowedHost at /...`
**Fix**: Add your hostname to ALLOWED_HOSTS in settings.py:
```python
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'your-hostname', '*']
```

---

## Git Submission

See Section 14 of the project documentation for complete Git commands.

Quick summary:
```bash
git init
git add .
git commit -m "Initial commit: Django Oracle Authentication"
git remote add origin https://github.com/yourusername/your-repo.git
git push -u origin main
```

---

## Oracle Database Details

| Setting | Value |
|---------|-------|
| Host | 140.238.254.50 |
| Port | 1521 |
| Service Name | orclpdb |
| Username | TESTUSER |
| Table | SYS_USERS |
| Driver | python-oracledb (thin mode) |

---

*Built with Django 4.2 • Oracle Database • PBKDF2-SHA256 Authentication*
