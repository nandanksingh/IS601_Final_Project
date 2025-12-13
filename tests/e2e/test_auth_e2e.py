# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 14: Authentication E2E Tests
# File: tests/e2e/test_auth_e2e.py
#
# Description:
# End-to-end authentication tests covering:
#   • Homepage
#   • Registration
#   • Login
#   • Token storage
#
# Uses unique users per run to ensure
# stable CI/CD execution.
# ----------------------------------------------------------

import os
import pytest
import uuid

BASE_URL = os.getenv("E2E_BASE_URL", "http://localhost:8000")


@pytest.mark.e2e
def test_homepage_loads(page):
    page.goto(BASE_URL)
    body = page.text_content("body") or ""
    assert "Welcome to Nandan's Calculations App" in body


@pytest.mark.e2e
def test_register_positive(page):
    """
    Positive Registration Flow
    """

    unique = uuid.uuid4().hex[:6]

    page.goto(f"{BASE_URL}/register")

    page.fill("#first_name", "Test")
    page.fill("#last_name", "User")
    page.fill("#username", f"auth_{unique}")
    page.fill("#email", f"auth_{unique}@example.com")
    page.fill("#mobile", f"7{unique[:9]}")
    page.fill("#password", "TestPass123")
    page.fill("#confirm_password", "TestPass123")

    page.click("#registerBtn")

    page.wait_for_selector("#message")
    message = page.text_content("#message") or ""

    assert "successful" in message.lower()


@pytest.mark.e2e
def test_register_password_mismatch(page):
    """
    Password mismatch should be caught client-side
    """

    unique = uuid.uuid4().hex[:6]

    page.goto(f"{BASE_URL}/register")

    page.fill("#first_name", "Bad")
    page.fill("#last_name", "User")
    page.fill("#username", f"bad_{unique}")
    page.fill("#email", f"bad_{unique}@example.com")
    page.fill("#mobile", f"6{unique[:9]}")
    page.fill("#password", "Password1")
    page.fill("#confirm_password", "Password2")

    page.click("#registerBtn")

    page.wait_for_selector("#message")
    message = page.text_content("#message") or ""

    assert "match" in message.lower()


@pytest.mark.e2e
def test_login_positive(page):
    """
    Login using a freshly registered user
    """

    unique = uuid.uuid4().hex[:6]
    email = f"login_{unique}@example.com"

    # Register first
    page.goto(f"{BASE_URL}/register")
    page.fill("#first_name", "Login")
    page.fill("#last_name", "User")
    page.fill("#username", f"login_{unique}")
    page.fill("#email", email)
    page.fill("#mobile", f"5{unique[:9]}")
    page.fill("#password", "TestPass123")
    page.fill("#confirm_password", "TestPass123")
    page.click("#registerBtn")
    page.wait_for_selector("#message")

    # Login
    page.goto(f"{BASE_URL}/login")
    page.fill("#email_or_mobile", email)
    page.fill("#password", "TestPass123")
    page.click("#loginBtn")

    page.wait_for_selector("#login_message")
    message = page.text_content("#login_message") or ""

    assert "successful" in message.lower()

    token = page.evaluate("localStorage.getItem('access_token')")
    assert token is not None
    assert len(token) > 20
