# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 13 / 14: Shared Playwright Fixtures
# File: tests/e2e/conftest.py
# ----------------------------------------------------------
# Description:
# Central pytest fixture hub for all E2E tests.
# Provides:
#   • FastAPI readiness check
#   • A single Playwright browser instance (session-wide)
#   • A fresh clean page for each test
#
# IMPORTANT:
# - We DO NOT create sync_playwright() manually here.
# - We rely on pytest-playwright's built-in fixtures.
# - This avoids the "Sync API inside asyncio loop" error.
# ----------------------------------------------------------

import os
import time
import pytest
import requests

BASE_URL = os.getenv("E2E_BASE_URL", "http://localhost:8000")


# ----------------------------------------------------------
# FastAPI Health Check
# ----------------------------------------------------------
def wait_for_app_ready(url=f"{BASE_URL}/health", timeout=30):
    """
    Poll the /health endpoint until FastAPI is ready.
    Prevents E2E tests from running before the server is live.
    """
    for _ in range(timeout):
        try:
            res = requests.get(url)
            if res.status_code == 200:
                return
        except Exception:
            pass
        time.sleep(1)

    pytest.fail("FastAPI failed to start within timeout.")


# ----------------------------------------------------------
# BROWSER FIXTURE (session scoped)
# Uses pytest-playwright built-in 'browser_type' fixture
# ----------------------------------------------------------
@pytest.fixture(scope="session")
def browser(browser_type):
    """
    Launch a single Chromium instance for all tests.

    NOTE:
    - We do NOT call sync_playwright().
    - browser_type is provided automatically by pytest-playwright.
    """
    wait_for_app_ready()
    browser = browser_type.launch(headless=True)
    yield browser
    browser.close()


# ----------------------------------------------------------
# PAGE FIXTURE (function scoped)
# ----------------------------------------------------------
@pytest.fixture
def page(browser):
    """
    Provides:
      • Isolated browser context
      • Fresh new page per test

    Prevents session leakage between tests.
    """
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()
