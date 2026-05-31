"""
auth_app/models.py

This file defines the Python representation of the Oracle database table.
Think of it as a Python class that mirrors your Oracle table exactly.

HOW IT WORKS:
- Each class = one database table
- Each attribute = one column
- We use Meta.db_table to tell Django the exact Oracle table name: SYS_USERS
- We use Meta.managed = False so Django does NOT try to create/alter/delete this table
  (the table already exists in Oracle — we just want to READ/WRITE it)

IMPORTANT: Column names in Oracle are uppercase. Django handles this automatically
when managed=False and you specify db_column for each field.
"""

from django.db import models


class SysUser(models.Model):
    """
    Mirrors the existing Oracle table: SYS_USERS
    
    Column mapping:
        Oracle Column           →   Python Attribute
        ─────────────────────────────────────────────
        USER_ID                 →   user_id
        EMPLOYEE_NUMBER         →   employee_number
        PASSWORD_HASH           →   password_hash
        FULL_NAME               →   full_name
        EMAIL                   →   email
        DEPARTMENT              →   department
        ROLE                    →   role
        IS_ACTIVE               →   is_active
        CREATED_AT              →   created_at
        LAST_LOGIN              →   last_login
    """

    # ── Primary Key ──────────────────────────────────────────────────────────
    user_id = models.AutoField(
        primary_key=True,
        db_column='USER_ID',           # Oracle column name
    )

    # ── Required Fields ───────────────────────────────────────────────────────
    employee_number = models.CharField(
        max_length=20,
        unique=True,
        db_column='EMPLOYEE_NUMBER',
    )

    password_hash = models.CharField(
        max_length=255,
        db_column='PASSWORD_HASH',
    )

    full_name = models.CharField(
        max_length=100,
        db_column='FULL_NAME',
    )

    # ── Optional Fields ───────────────────────────────────────────────────────
    email = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        db_column='EMAIL',
    )

    department = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        db_column='DEPARTMENT',
    )

    role = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        db_column='ROLE',
    )

    is_active = models.IntegerField(
        default=1,
        db_column='IS_ACTIVE',
        # Oracle uses NUMBER(1): 1 = active, 0 = inactive
    )

    created_at = models.DateTimeField(
        auto_now_add=False,     # We set this manually on registration
        blank=True,
        null=True,
        db_column='CREATED_AT',
    )

    last_login = models.DateTimeField(
        blank=True,
        null=True,
        db_column='LAST_LOGIN',
    )

    class Meta:
        # ── Tell Django the exact Oracle table name ───────────────────────────
        db_table = 'SYS_USERS'

        # ── CRITICAL: Don't let Django manage (create/alter/delete) this table!
        # The table already exists in Oracle.
        managed = True

    def __str__(self):
        """What Django shows when printing this object — useful for debugging."""
        return f"{self.employee_number} — {self.full_name}"
