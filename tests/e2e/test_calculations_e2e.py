# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 14: Calculation BREAD E2E Tests
# File: tests/e2e/test_calculations_e2e.py
# ----------------------------------------------------------
# Description:
# Full end-to-end test covering:
#   • Login
#   • Create calculation
#   • Browse calculation history
#   • View calculation (popup)
#   • Edit calculation (popup)
#   • Delete calculation
# ----------------------------------------------------------

import os
import pytest

BASE_URL = os.getenv("E2E_BASE_URL", "http://localhost:8000")


@pytest.mark.e2e
def test_calculation_bread_flow(page):
    # ----------------------------------------------------------
    # Login
    # ----------------------------------------------------------
    page.goto(f"{BASE_URL}/login")
    page.fill("#email_or_mobile", "test@example.com")
    page.fill("#password", "TestPass123")
    page.click("#loginBtn")
    page.wait_for_url("**/dashboard")

    # ----------------------------------------------------------
    # Create Calculation
    # ----------------------------------------------------------
    page.select_option("#calcType", "add")
    page.fill("#numA", "10")
    page.fill("#numB", "5")
    page.click("button[type='submit']")

    page.wait_for_selector("#createMessage")
    message = page.text_content("#createMessage") or ""
    assert "result" in message.lower()

    # ----------------------------------------------------------
    # Browse Calculations
    # ----------------------------------------------------------
    page.wait_for_selector("table tbody tr")

    # ----------------------------------------------------------
    # View Calculation (Popup)
    # ----------------------------------------------------------
    page.locator("text=View").first.click()
    page.wait_for_selector("text=Calculation Details")
    page.locator("text=Close").click()

    # ----------------------------------------------------------
    # Edit Calculation (Popup)
    # ----------------------------------------------------------
    page.locator("text=Edit").first.click()
    page.fill("#editA", "20")
    page.fill("#editB", "2")
    page.locator("text=Update").click()

    # ----------------------------------------------------------
    # Delete Calculation
    # ----------------------------------------------------------
    page.locator("text=Delete").first.click()
