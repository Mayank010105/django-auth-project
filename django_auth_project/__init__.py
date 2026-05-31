"""
django_auth_project/__init__.py

CRITICAL FILE — Do not delete or modify.

This file runs when Django starts up.
It patches Django's Oracle backend to use the modern 'oracledb' library
(python-oracledb) instead of the older 'cx_Oracle' library.

Why this is needed:
- Django's built-in Oracle backend was written for cx_Oracle
- We use oracledb (the newer replacement) which is easier to install
- This one-line patch makes them compatible
- With use_thin_mode=True in settings.py, NO Oracle Client installation is required
"""

import oracledb
oracledb.version = "8.3.0"  # Trick Django into thinking cx_Oracle 8.3.0 is installed

import sys
sys.modules["cx_Oracle"] = oracledb   # Replace cx_Oracle module with oracledb
