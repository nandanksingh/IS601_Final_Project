# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 13: Login Page E2E Tests
# File: tests/e2e/test_login.py
#
# Description:
# Focused login-only tests.
# Uses unique registration before login
# to ensure isolation and repeatability.
# ----------------------------------------------------------

import pytest
import uuid

BASE_URL = "http://localhost:8000"


@pytest.mark.e2e
def test_login_success(page):
    """
    Positive login test
    """

    unique = uuid.uuid4().hex[:6]
    email = f"user_{unique}@example.com"

    # Register user
    page.goto(f"{BASE_URL}/register")
    page.fill("#first_name", "Login")
    page.fill("#last_name", "User")
    page.fill("#username", f"user_{unique}")
    page.fill("#email", email)
    page.fill("#mobile", f"4{unique[:9]}")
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


@pytest.mark.e2e
def test_login_wrong_password(page):
    """
    Negative login test
    """

    unique = uuid.uuid4().hex[:6]
    email = f"user_{unique}@example.com"

    # Register user
    page.goto(f"{BASE_URL}/register")
    page.fill("#first_name", "Wrong")
    page.fill("#last_name", "Pass")
    page.fill("#username", f"user_{unique}")
    page.fill("#email", email)
    page.fill("#mobile", f"3{unique[:9]}")
    page.fill("#password", "TestPass123")
    page.fill("#confirm_password", "TestPass123")
    page.click("#registerBtn")
    page.wait_for_selector("#message")

    # Login with wrong password
    page.goto(f"{BASE_URL}/login")
    page.fill("#email_or_mobile", email)
    page.fill("#password", "WrongPass123")
    page.click("#loginBtn")

    page.wait_for_selector("#login_message")
    message = page.text_content("#login_message") or ""

    assert "invalid" in message.lower()
