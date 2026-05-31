"""
auth_app/forms.py

Forms are Python classes that:
1. Define what fields appear in the HTML form
2. Validate the data the user submits
3. Return error messages if something is wrong

We use plain Django forms (not ModelForms) for more control over validation.

HOW FORMS WORK IN DJANGO:
    1. User submits HTML form  →  Browser sends POST request
    2. Django creates form object with the POST data
    3. form.is_valid() runs all the validators below
    4. If valid: views.py saves the data / logs the user in
    5. If invalid: the form re-renders with error messages shown
"""

from django import forms


# ─────────────────────────────────────────────────────────────────────────────
# REGISTRATION FORM
# ─────────────────────────────────────────────────────────────────────────────
class RegistrationForm(forms.Form):
    """
    Fields shown on the registration page:
      - Employee Number
      - Full Name
      - Email
      - Password
      - Confirm Password
    """

    employee_number = forms.CharField(
        label='Employee Number',
        max_length=20,
        min_length=2,
        widget=forms.TextInput(attrs={
            'placeholder': 'e.g. EMP001',
            'class': 'form-input',
            'autocomplete': 'off',
        }),
        error_messages={
            'required': 'Employee number is required.',
            'max_length': 'Employee number cannot exceed 20 characters.',
        }
    )

    full_name = forms.CharField(
        label='Full Name',
        max_length=100,
        min_length=2,
        widget=forms.TextInput(attrs={
            'placeholder': 'e.g. John Smith',
            'class': 'form-input',
        }),
        error_messages={
            'required': 'Full name is required.',
        }
    )

    email = forms.EmailField(
        label='Email Address',
        max_length=150,
        required=False,   # Email is optional in the Oracle table
        widget=forms.EmailInput(attrs={
            'placeholder': 'e.g. john@company.com',
            'class': 'form-input',
        }),
    )

    password = forms.CharField(
        label='Password',
        min_length=6,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Minimum 6 characters',
            'class': 'form-input',
            'autocomplete': 'new-password',
        }),
        error_messages={
            'required': 'Password is required.',
            'min_length': 'Password must be at least 6 characters.',
        }
    )

    confirm_password = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Re-enter your password',
            'class': 'form-input',
        }),
        error_messages={
            'required': 'Please confirm your password.',
        }
    )

    def clean_employee_number(self):
        """
        Custom validator: make sure the employee number is uppercase
        and has no spaces.
        
        clean_<fieldname>() methods run automatically when form.is_valid() is called.
        They must return the (possibly modified) value.
        """
        value = self.cleaned_data.get('employee_number', '').strip().upper()
        if ' ' in value:
            raise forms.ValidationError('Employee number cannot contain spaces.')
        return value

    def clean(self):
        """
        Cross-field validator: runs AFTER all individual field validators.
        Used here to check that password == confirm_password.
        
        self.cleaned_data contains already-validated values.
        """
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:
            if password != confirm_password:
                # Add error to the confirm_password field specifically
                self.add_error('confirm_password', 'Passwords do not match.')

        return cleaned_data


# ─────────────────────────────────────────────────────────────────────────────
# LOGIN FORM
# ─────────────────────────────────────────────────────────────────────────────
class LoginForm(forms.Form):
    """
    Fields shown on the login page:
      - Employee Number
      - Password
    """

    employee_number = forms.CharField(
        label='Employee Number',
        max_length=20,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your employee number',
            'class': 'form-input',
            'autocomplete': 'off',
            'autofocus': True,      # Cursor automatically lands here on page load
        }),
        error_messages={
            'required': 'Please enter your employee number.',
        }
    )

    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter your password',
            'class': 'form-input',
        }),
        error_messages={
            'required': 'Please enter your password.',
        }
    )

    def clean_employee_number(self):
        """Strip whitespace and convert to uppercase for consistent lookup."""
        return self.cleaned_data.get('employee_number', '').strip().upper()
