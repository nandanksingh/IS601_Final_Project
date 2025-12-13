# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 13 / 14: Registration Page E2E Tests
# File: tests/e2e/test_register.py
#
# Description:
# End-to-end tests for user registration.
# Uses unique user data per run to avoid
# backend uniqueness conflicts (email/username).
# ----------------------------------------------------------

import pytest
import uuid

BASE_URL = "http://localhost:8000"


@pytest.mark.e2e
def test_register_success(page):
    """
    Positive Test:
    Register a new user with valid details.
    Expected:
        • Success message displayed
    """

    unique = uuid.uuid4().hex[:6]

    page.goto(f"{BASE_URL}/register")

    page.fill("#first_name", "Play")
    page.fill("#last_name", "Wright")
    page.fill("#username", f"user_{unique}")
    page.fill("#email", f"user_{unique}@example.com")
    page.fill("#mobile", f"9{unique[:9]}")
    page.fill("#password", "StrongPass123")
    page.fill("#confirm_password", "StrongPass123")

    page.click("#registerBtn")

    page.wait_for_selector("#message")
    message = page.text_content("#message") or ""

    assert "successful" in message.lower()


@pytest.mark.e2e
def test_register_short_password(page):
    """
    Negative Test:
    Attempt registration with a short password.
    Expected:
        • Password-related error message
    """

    unique = uuid.uuid4().hex[:6]

    page.goto(f"{BASE_URL}/register")

    page.fill("#first_name", "Short")
    page.fill("#last_name", "Pass")
    page.fill("#username", f"short_{unique}")
    page.fill("#email", f"short_{unique}@example.com")
    page.fill("#mobile", f"8{unique[:9]}")
    page.fill("#password", "12")
    page.fill("#confirm_password", "12")

    page.click("#registerBtn")

    page.wait_for_selector("#message")
    message = page.text_content("#message") or ""

    assert "password" in message.lower()
