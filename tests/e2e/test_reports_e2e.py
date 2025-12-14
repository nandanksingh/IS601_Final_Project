# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 14: Reports Summary E2E Test
# File: tests/e2e/test_reports_e2e.py
#
# Description:
# Verifies that the authenticated user can:
#   • Register & log in
#   • Access /reports/summary
#   • View analytics inside dashboard UI
#
# Important:
# Avoids manual sync_playwright() calls (which break pytest)
# and instead uses the provided Playwright fixtures.
# ----------------------------------------------------------

import pytest
import uuid

BASE_URL = "http://localhost:8000"


# Helper: Generate valid mobile
def generate_mobile():
    return str(uuid.uuid4().int)[0:10]


# Helper: Register + Login
def register_and_login(page):
    uid = uuid.uuid4().hex[:6]
    email = f"report_{uid}@example.com"
    mobile = generate_mobile()

    # Register
    page.goto(f"{BASE_URL}/register")
    page.fill("#first_name", "Report")
    page.fill("#last_name", "User")
    page.fill("#username", f"report_{uid}")
    page.fill("#email", email)
    page.fill("#mobile", mobile)
    page.fill("#password", "ReportPass123")
    page.fill("#confirm_password", "ReportPass123")
    page.click("#registerBtn")
    page.wait_for_selector("#message")

    # Login
    page.goto(f"{BASE_URL}/login")
    page.fill("#email_or_mobile", email)
    page.fill("#password", "ReportPass123")
    page.click("#loginBtn")

    # Wait for dashboard
    page.wait_for_url("**/dashboard", timeout=45000)


# ----------------------------------------------------------
# TEST: Reports summary renders
# ----------------------------------------------------------
@pytest.mark.e2e
def test_reports_summary_e2e(page):
    """
    Steps:
      1. Register & login
      2. Visit dashboard
      3. Verify report summary box loads analytics
    """

    register_and_login(page)

    # Reports box must be present
    page.wait_for_selector("#reportSummary")

    content = page.text_content("#reportSummary") or ""

    # Expect analytics fields
    assert "total" in content.lower()
    assert "average" in content.lower()
    assert "count" in content.lower()
