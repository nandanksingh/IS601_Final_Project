# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 13: Login Page E2E Tests
# File: tests/e2e/test_login.py
#
# Description:
# End-to-end tests focused solely on login functionality.
# Each test creates a unique user to ensure:
#   • Isolation between tests
#   • No duplicate username/email conflicts
#   • Predictable CI/CD execution
# ----------------------------------------------------------

import pytest
import uuid

BASE_URL = "http://localhost:8000"


# ----------------------------------------------------------
# Helper: Generate valid 10-digit mobile numbers
# ----------------------------------------------------------
def generate_mobile():
    """
    Produces a guaranteed 10-digit numeric mobile string.
    Prevents schema validation errors caused by short or
    non-numeric values.
    """
    unique_int = uuid.uuid4().int
    return str(unique_int)[0:10]


# ----------------------------------------------------------
# TEST 1: Successful login
# ----------------------------------------------------------
@pytest.mark.e2e
def test_login_success(page):
    """
    Positive E2E login test.

    Workflow:
      1. Register a valid new user
      2. Log in with correct credentials
      3. Assert successful login message
      4. Verify token stored in localStorage
    """

    unique = uuid.uuid4().hex[:6]
    email = f"user_{unique}@example.com"
    mobile = generate_mobile()

    # Step 1: Register the user
    page.goto(f"{BASE_URL}/register")
    page.fill("#first_name", "Login")
    page.fill("#last_name", "User")
    page.fill("#username", f"user_{unique}")
    page.fill("#email", email)
    page.fill("#mobile", mobile)
    page.fill("#password", "TestPass123")
    page.fill("#confirm_password", "TestPass123")
    page.click("#registerBtn")
    page.wait_for_selector("#message")  # registration result

    # Step 2: Perform login
    page.goto(f"{BASE_URL}/login")
    page.fill("#email_or_mobile", email)
    page.fill("#password", "TestPass123")
    page.click("#loginBtn")

    # Read login result
    page.wait_for_selector("#login_message")
    message = page.text_content("#login_message") or ""

    # Step 3: Validate result
    assert "successful" in message.lower()

    # Step 4: Verify JWT token is saved
    token = page.evaluate("localStorage.getItem('access_token')")
    assert token is not None
    assert len(token) > 20


# ----------------------------------------------------------
# TEST 2: Login fails with wrong password
# ----------------------------------------------------------
@pytest.mark.e2e
def test_login_wrong_password(page):
    """
    Negative login test.

    Workflow:
      1. Register a valid new user
      2. Attempt login with incorrect password
      3. Assert UI displays an 'invalid' message
    """

    unique = uuid.uuid4().hex[:6]
    email = f"user_{unique}@example.com"
    mobile = generate_mobile()

    # Step 1: Register the user
    page.goto(f"{BASE_URL}/register")
    page.fill("#first_name", "Wrong")
    page.fill("#last_name", "Pass")
    page.fill("#username", f"user_{unique}")
    page.fill("#email", email)
    page.fill("#mobile", mobile)
    page.fill("#password", "TestPass123")
    page.fill("#confirm_password", "TestPass123")
    page.click("#registerBtn")
    page.wait_for_selector("#message")

    # Step 2: Attempt login with incorrect password
    page.goto(f"{BASE_URL}/login")
    page.fill("#email_or_mobile", email)
    page.fill("#password", "WrongPass123")
    page.click("#loginBtn")

    # Read login error message
    page.wait_for_selector("#login_message")
    message = page.text_content("#login_message") or ""

    # Step 3: Validate result
    assert "invalid" in message.lower()
