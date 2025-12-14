# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 14: Calculations E2E Tests
# File: tests/e2e/test_calculations_e2e.py
#
# Description:
# End-to-end tests verifying:
#   • User login flow
#   • Performing a calculation
#   • Viewing history
#   • Basic correctness of UI interactions
# ----------------------------------------------------------

import pytest
import uuid

BASE_URL = "http://localhost:8000"


# ----------------------------------------------------------
# Helper: Generate valid 10-digit mobile
# ----------------------------------------------------------
def generate_mobile():
    return str(uuid.uuid4().int)[0:10]


# ----------------------------------------------------------
# Helper: Register + Login + Wait for dashboard
# ----------------------------------------------------------
def register_and_login(page):
    """
    Registers a new user and logs them in, waiting until
    dashboard successfully loads.
    """

    unique = uuid.uuid4().hex[:6]
    email = f"user_{unique}@example.com"
    mobile = generate_mobile()

    # Register
    page.goto(f"{BASE_URL}/register")
    page.fill("#first_name", "Calc")
    page.fill("#last_name", "User")
    page.fill("#username", f"calc_{unique}")
    page.fill("#email", email)
    page.fill("#mobile", mobile)
    page.fill("#password", "CalcPass123")
    page.fill("#confirm_password", "CalcPass123")
    page.click("#registerBtn")
    page.wait_for_selector("#message")

    # Login
    page.goto(f"{BASE_URL}/login")
    page.fill("#email_or_mobile", email)
    page.fill("#password", "CalcPass123")
    page.click("#loginBtn")

    # Wait for dashboard redirect
    page.wait_for_url("**/dashboard", timeout=45000)


# ----------------------------------------------------------
# TEST: Full calculation flow
# ----------------------------------------------------------
@pytest.mark.e2e
def test_full_phase1_calculation_flow(page):
    """
    Complete flow:
      1. Register & login
      2. Perform ADD calculation (3 + 5)
      3. Verify result displayed
      4. Verify history updated
    """

    register_and_login(page)

    # Fill calculation form
    page.fill("#numA", "3")
    page.fill("#numB", "5")
    page.select_option("#calcType", "add")

    page.click("button[type=submit]")

    # Check displayed result
    page.wait_for_selector("#createMessage")
    msg = page.text_content("#createMessage") or ""
    assert "8" in msg  # 3 + 5 = 8

    # Check history table updated
    page.wait_for_selector("#historyTableBody")
    body = page.text_content("#historyTableBody") or ""
    assert "add" in body.lower()
    assert "3" in body
    assert "5" in body
    assert "8" in body
