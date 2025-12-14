# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 14: Registration Page E2E Tests
# File: tests/e2e/test_register.py
#
# Description:
# End-to-end tests for user registration.
# Each test uses unique values and valid 10-digit mobile
# numbers to avoid schema validation errors and CI issues.
# ----------------------------------------------------------

import pytest
import uuid

BASE_URL = "http://localhost:8000"


# ----------------------------------------------------------
# Helper: Generate valid 10-digit mobile numbers
# ----------------------------------------------------------
def generate_mobile():
    return str(uuid.uuid4().int)[0:10]


# ----------------------------------------------------------
# TEST 1: Successful registration
# ----------------------------------------------------------
@pytest.mark.e2e
def test_register_success(page):
    """
    Register a new user with valid details.
    Expect a success message.
    """

    unique = uuid.uuid4().hex[:6]
    mobile = generate_mobile()

    page.goto(f"{BASE_URL}/register")

    page.fill("#first_name", "Play")
    page.fill("#last_name", "Wright")
    page.fill("#username", f"user_{unique}")
    page.fill("#email", f"user_{unique}@example.com")
    page.fill("#mobile", mobile)
    page.fill("#password", "StrongPass123")
    page.fill("#confirm_password", "StrongPass123")

    page.click("#registerBtn")
    page.wait_for_selector("#message")

    msg = page.text_content("#message") or ""
    assert "successful" in msg.lower()


# ----------------------------------------------------------
# TEST 2: Short password error
# ----------------------------------------------------------
@pytest.mark.e2e
def test_register_short_password(page):
    """
    Register using a short password.
    Expect a password-related error message.
    """

    unique = uuid.uuid4().hex[:6]
    mobile = generate_mobile()

    page.goto(f"{BASE_URL}/register")

    page.fill("#first_name", "Short")
    page.fill("#last_name", "Pass")
    page.fill("#username", f"short_{unique}")
    page.fill("#email", f"short_{unique}@example.com")
    page.fill("#mobile", mobile)
    page.fill("#password", "12")
    page.fill("#confirm_password", "12")

    page.click("#registerBtn")
    page.wait_for_selector("#message")

    msg = page.text_content("#message") or ""
    assert "password" in msg.lower()
