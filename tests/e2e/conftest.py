# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment 13 / 14: Shared Playwright Fixtures
# File: tests/e2e/conftest.py
# ----------------------------------------------------------
# Description:
# Centralized pytest fixtures for all End-to-End (E2E) tests.
# This file provides:
#   • FastAPI readiness check
#   • A single Chromium browser instance per test session
#   • A fresh isolated browser page for each test
#
# IMPORTANT:
# Pytest auto-discovers fixtures ONLY from files named
# `conftest.py`. Do not rename this file.
# ----------------------------------------------------------

import os
import time
import pytest
import requests
from playwright.sync_api import sync_playwright

# Base URL for E2E tests (Docker / CI compatible)
BASE_URL = os.getenv("E2E_BASE_URL", "http://localhost:8000")


# ----------------------------------------------------------
# FastAPI Health Check Helper
# ----------------------------------------------------------
def wait_for_app_ready(url=f"{BASE_URL}/health", timeout=30):
    """
    Poll the /health endpoint until FastAPI is ready.
    Fails the test session if the server does not start.
    """
    for _ in range(timeout):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return
        except Exception:
            pass
        time.sleep(1)

    pytest.fail("FastAPI failed to start within timeout.")


# ----------------------------------------------------------
# Playwright Browser Fixture (Session Scoped)
# ----------------------------------------------------------
@pytest.fixture(scope="session")
def browser():
    """
    Launch a single Chromium browser for the entire test session.
    Headless mode ensures CI compatibility.
    """
    wait_for_app_ready()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


# ----------------------------------------------------------
# Playwright Page Fixture (Function Scoped)
# ----------------------------------------------------------
@pytest.fixture
def page(browser):
    """
    Provides a clean browser context and page for each test.
    Ensures test isolation and prevents state leakage.
    """
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()
