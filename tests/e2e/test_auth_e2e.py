# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 14: Authentication E2E Tests
# File: tests/e2e/test_auth_e2e.py
#
# Description:
# End-to-end authentication tests covering:
#   • Homepage rendering
#   • User registration
#   • Login workflow
#   • Token storage validation
#
# Each test uses unique values to prevent collisions and
# ensure stable execution in CI/CD environments.
# ----------------------------------------------------------

import os
import pytest
import uuid

BASE_URL = os.getenv("E2E_BASE_URL", "http://localhost:8000")


# ----------------------------------------------------------
# Helper: Generate valid 10-digit mobile numbers
# ----------------------------------------------------------
def generate_mobile():
    """
    Produces a guaranteed valid 10-digit numeric mobile string.
    Ensures consistent passing through mobile number validation.
    """
    return str(uuid.uuid4().int)[0:10]


# ----------------------------------------------------------
# TEST 1: Homepage loads
# ----------------------------------------------------------
@pytest.mark.e2e
def test_homepage_loads(page):
    """
    Verify homepage renders correctly and contains
    expected welcome text.
    """
    page.goto(BASE_URL)
    body = page.text_content("body") or ""
    assert "Welcome to Nandan's Calculations App" in body


# ----------------------------------------------------------
# TEST 2: Successful Registration
# ----------------------------------------------------------
@pytest.mark.e2e
def test_register_positive(page):
    """
    Positive registration test.
    Steps:
      1. Open registration page
      2. Fill valid user data
      3. Submit and assert success message
    """

    unique = uuid.uuid4().hex[:6]
    mobile = generate_mobile()

    page.goto(f"{BASE_URL}/register")

    page.fill("#first_name", "Test")
    page.fill("#last_name", "User")
    page.fill("#username", f"auth_{unique}")
    page.fill("#email", f"auth_{unique}@example.com")
    page.fill("#mobile", mobile)
    page.fill("#password", "TestPass123")
    page.fill("#confirm_password", "TestPass123")

    page.click("#registerBtn")

    page.wait_for_selector("#message")
    message = page.text_content("#message") or ""

    assert "successful" in message.lower()


# ----------------------------------------------------------
# TEST 3: Password Mismatch
# ----------------------------------------------------------
@pytest.mark.e2e
def test_register_password_mismatch(page):
    """
    Negative registration test verifying that password
    mismatch is caught on the client/UI side.
    """

    unique = uuid.uuid4().hex[:6]
    mobile = generate_mobile()

    page.goto(f"{BASE_URL}/register")

    page.fill("#first_name", "Bad")
    page.fill("#last_name", "User")
    page.fill("#username", f"bad_{unique}")
    page.fill("#email", f"bad_{unique}@example.com")
    page.fill("#mobile", mobile)
    page.fill("#password", "Password1")
    page.fill("#confirm_password", "Password2")

    page.click("#registerBtn")

    page.wait_for_selector("#message")
    message = page.text_content("#message") or ""

    assert "match" in message.lower()


# ----------------------------------------------------------
# TEST 4: Successful Login
# ----------------------------------------------------------
@pytest.mark.e2e
def test_login_positive(page):
    """
    Login using a freshly registered user.
    Steps:
      1. Register user
      2. Login with same credentials
      3. Expect success + token saved
    """

    unique = uuid.uuid4().hex[:6]
    email = f"login_{unique}@example.com"
    mobile = generate_mobile()

    # -------------------
    # Register user
    # -------------------
    page.goto(f"{BASE_URL}/register")
    page.fill("#first_name", "Login")
    page.fill("#last_name", "User")
    page.fill("#username", f"login_{unique}")
    page.fill("#email", email)
    page.fill("#mobile", mobile)
    page.fill("#password", "TestPass123")
    page.fill("#confirm_password", "TestPass123")
    page.click("#registerBtn")
    page.wait_for_selector("#message")

    # -------------------
    # Login attempt
    # -------------------
    page.goto(f"{BASE_URL}/login")
    page.fill("#email_or_mobile", email)
    page.fill("#password", "TestPass123")
    page.click("#loginBtn")

    page.wait_for_selector("#login_message")
    message = page.text_content("#login_message") or ""

    assert "successful" in message.lower()

    # Verify token is stored
    token = page.evaluate("localStorage.getItem('access_token')")
    assert token is not None
    assert len(token) > 20
