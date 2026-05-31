"""
auth_app/views.py

This is the BRAIN of the application. Views receive HTTP requests,
do the work (validate forms, talk to the database, hash passwords),
and return HTTP responses (usually rendered HTML pages).

FLOW OVERVIEW:
─────────────────────────────────────────────────────────────────────────
URL visited      →   urls.py routes to view   →   view does work   →   returns HTML
─────────────────────────────────────────────────────────────────────────

    /register/   →   register_view()   →   create user in Oracle   →   login.html
    /login/      →   login_view()      →   check credentials       →   dashboard.html
    /dashboard/  →   dashboard_view()  →   show welcome message    →   dashboard.html
    /logout/     →   logout_view()     →   clear session           →   login.html

PASSWORD HASHING (PBKDF2):
─────────────────────────────────────────────────────────────────────────
We use Django's built-in make_password() and check_password() functions.
These use PBKDF2-SHA256 (Password-Based Key Derivation Function 2).

How PBKDF2 works in simple terms:
    1. Takes your plain password (e.g. "MyPass123")
    2. Adds a random "salt" (prevents rainbow table attacks)
    3. Runs SHA256 hashing 870,000 times (makes brute force very slow)
    4. Produces a string like: pbkdf2_sha256$870000$SALT$HASH

    Stored in PASSWORD_HASH column.
    NEVER stored as plain text.
─────────────────────────────────────────────────────────────────────────
"""

from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone
from django.db import IntegrityError

from .models import SysUser
from .forms import RegistrationForm, LoginForm


# ─────────────────────────────────────────────────────────────────────────────
# HELPER: SESSION CHECK
# ─────────────────────────────────────────────────────────────────────────────
def is_logged_in(request):
    """
    Returns True if the user has a valid session (is logged in).
    
    HOW SESSIONS WORK:
        - When a user logs in, we store their user_id in request.session
        - Django stores this session in the database (django_session table)
        - A session cookie in the browser links to that database row
        - On every page load, Django automatically loads the session data
        - We check for 'user_id' key to know if they're logged in
    """
    return 'user_id' in request.session


# ─────────────────────────────────────────────────────────────────────────────
# VIEW 1: REGISTER
# ─────────────────────────────────────────────────────────────────────────────
def register_view(request):
    """
    Handles the registration page at /register/
    
    GET request  (user visits the page):
        → Show the blank registration form
    
    POST request (user submits the form):
        → Validate all fields
        → Check employee number isn't already taken
        → Hash the password using PBKDF2
        → Save the new user to Oracle SYS_USERS
        → Redirect to login page with success message
    """

    # If already logged in, go straight to dashboard
    if is_logged_in(request):
        return redirect('dashboard')

    error_message = None
    success_message = None

    if request.method == 'POST':
        # Create form object WITH the submitted data
        form = RegistrationForm(request.POST)

        if form.is_valid():
            # All validators passed — get the clean values
            employee_number = form.cleaned_data['employee_number']
            full_name       = form.cleaned_data['full_name']
            email           = form.cleaned_data['email']
            plain_password  = form.cleaned_data['password']

            # ── Check if employee number already exists in Oracle ──────────────
            if SysUser.objects.filter(employee_number=employee_number).exists():
                error_message = f'Employee number "{employee_number}" is already registered. Please log in.'
            else:
                # ── HASH THE PASSWORD using PBKDF2-SHA256 ──────────────────────
                # make_password() does everything:
                #   1. Generates a random salt
                #   2. Runs PBKDF2-SHA256 with 870,000 iterations
                #   3. Returns: "pbkdf2_sha256$870000$<salt>$<hash>"
                hashed_password = make_password(plain_password)

                # ── CREATE the new user in Oracle ──────────────────────────────
                try:
                    new_user = SysUser(
                        employee_number = employee_number,
                        password_hash   = hashed_password,
                        full_name       = full_name,
                        email           = email if email else None,
                        is_active       = 1,                    # Active by default
                        created_at      = timezone.now(),       # Current timestamp
                        last_login      = None,                 # Not logged in yet
                        role            = 'USER',               # Default role
                    )
                    new_user.save()   # This runs: INSERT INTO SYS_USERS (...) VALUES (...)

                    # ── Success! Redirect to login page ───────────────────────
                    return redirect('login_with_message')

                except IntegrityError:
                    # Rare: duplicate key error from Oracle (race condition)
                    error_message = 'This employee number is already taken. Please try again.'
                except Exception as e:
                    # Catch all other Oracle/Django errors
                    error_message = f'Registration failed. Database error: {str(e)}'

    else:
        # GET request — show empty form
        form = RegistrationForm()

    # Render the template and pass the form + any messages to it
    return render(request, 'auth_app/register.html', {
        'form': form,
        'error_message': error_message,
        'success_message': success_message,
    })


# ─────────────────────────────────────────────────────────────────────────────
# VIEW 2: REGISTRATION SUCCESS REDIRECT
# ─────────────────────────────────────────────────────────────────────────────
def register_success_view(request):
    """
    Shown after successful registration.
    Displays login page with a success message.
    
    Uses GET parameter ?registered=1 to detect success.
    """
    form = LoginForm()
    return render(request, 'auth_app/login.html', {
        'form': form,
        'success_message': '✅ Registration successful! Please log in with your credentials.',
    })


# ─────────────────────────────────────────────────────────────────────────────
# VIEW 3: LOGIN
# ─────────────────────────────────────────────────────────────────────────────
def login_view(request):
    """
    Handles the login page at /login/
    
    GET request:
        → Show blank login form
    
    POST request:
        → Look up user by EMPLOYEE_NUMBER in Oracle
        → Verify IS_ACTIVE = 1
        → Verify password using PBKDF2 check
        → Create session if valid
        → Redirect to dashboard
    """

    # If already logged in, skip login page
    if is_logged_in(request):
        return redirect('dashboard')

    error_message = None

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            employee_number = form.cleaned_data['employee_number']
            plain_password  = form.cleaned_data['password']

            # ── Step 1: Find user in Oracle by EMPLOYEE_NUMBER ─────────────────
            try:
                user = SysUser.objects.get(employee_number=employee_number)
            except SysUser.DoesNotExist:
                # User not found — use vague message (don't reveal which field was wrong)
                error_message = 'Invalid employee number or password.'
                return render(request, 'auth_app/login.html', {
                    'form': form,
                    'error_message': error_message,
                })

            # ── Step 2: Check IS_ACTIVE = 1 ───────────────────────────────────
            if user.is_active != 1:
                error_message = 'Your account has been deactivated. Please contact your administrator.'
                return render(request, 'auth_app/login.html', {
                    'form': form,
                    'error_message': error_message,
                })

            # ── Step 3: Verify password using PBKDF2 ──────────────────────────
            # check_password() does:
            #   1. Extracts the salt from the stored hash
            #   2. Hashes the submitted password with that same salt
            #   3. Compares the result with the stored hash
            #   Returns True if they match, False if not
            if not check_password(plain_password, user.password_hash):
                error_message = 'Invalid employee number or password.'
                return render(request, 'auth_app/login.html', {
                    'form': form,
                    'error_message': error_message,
                })

            # ── Step 4: All checks passed — create session ────────────────────
            # Store user info in the session (server-side, secure)
            request.session['user_id']          = user.user_id
            request.session['employee_number']   = user.employee_number
            request.session['full_name']         = user.full_name
            request.session['email']             = user.email or ''
            request.session['role']              = user.role or 'USER'

            # ── Step 5: Update LAST_LOGIN timestamp in Oracle ─────────────────
            user.last_login = timezone.now()
            user.save(update_fields=['last_login'])   # Only update this one column

            # ── Step 6: Redirect to dashboard ─────────────────────────────────
            return redirect('dashboard')

    else:
        # GET request
        form = LoginForm()

    return render(request, 'auth_app/login.html', {
        'form': form,
        'error_message': error_message,
    })


# ─────────────────────────────────────────────────────────────────────────────
# VIEW 4: DASHBOARD (Protected — login required)
# ─────────────────────────────────────────────────────────────────────────────
def dashboard_view(request):
    """
    The dashboard page at /dashboard/
    
    PROTECTED: Only accessible if the user is logged in.
    If not logged in → redirected to /login/
    
    Shows:
        - Welcome message with FULL_NAME
        - Employee number
        - Role
        - Email
        - Last login time
    """

    # ── Session Check ─────────────────────────────────────────────────────────
    # This is how we protect pages: check for session key before doing anything
    if not is_logged_in(request):
        return redirect('login')   # Send to login page if not logged in

    # ── Get user data from session ────────────────────────────────────────────
    # All this data was stored in the session during login
    context = {
        'full_name':       request.session.get('full_name', 'User'),
        'employee_number': request.session.get('employee_number', ''),
        'email':           request.session.get('email', ''),
        'role':            request.session.get('role', 'USER'),
    }

    # ── Optional: Fetch fresh data from Oracle ────────────────────────────────
    # (uncomment if you want real-time data instead of session data)
    # try:
    #     user = SysUser.objects.get(user_id=request.session['user_id'])
    #     context['last_login'] = user.last_login
    # except SysUser.DoesNotExist:
    #     return redirect('logout')

    return render(request, 'auth_app/dashboard.html', context)


# ─────────────────────────────────────────────────────────────────────────────
# VIEW 5: LOGOUT
# ─────────────────────────────────────────────────────────────────────────────
def logout_view(request):
    """
    Logs the user out at /logout/
    
    HOW LOGOUT WORKS:
        1. request.session.flush() deletes all session data
           - Clears the session from the database
           - Clears the session cookie from the browser
        2. User is redirected to login page
    
    After this, is_logged_in(request) returns False.
    """
    request.session.flush()   # Destroys the session completely
    return redirect('login')
