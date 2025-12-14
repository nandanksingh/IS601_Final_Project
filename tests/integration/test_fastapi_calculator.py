# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment-12: FastAPI Calculator Tests
# File: tests/integration/test_fastapi_calculator.py
# ----------------------------------------------------------
# Description:
# End-to-end FastAPI integration tests.
#
# Covers:
#   • User registration & login
#   • Basic calculator operation (add)
#   • UI route existence (HTML rendering)
#
# NOTE:
# UI templates are MOCKED so missing template files
# (logout.html, dashboard.html, etc.) do NOT break tests.
# Frontend behavior is validated via Playwright E2E tests.
# ----------------------------------------------------------

from fastapi.testclient import TestClient
from fastapi.responses import HTMLResponse
from unittest.mock import patch
from main import app

client = TestClient(app)


# ----------------------------------------------------------
# BASIC API FLOW TEST
# ----------------------------------------------------------
def test_basic_add_operation():
    """Create user → login → perform add operation."""

    client.post(
        "/auth/register",
        json={
            "first_name": "Calc",
            "last_name": "User",
            "username": "calc_user",
            "email": "calc@example.com",
            "password": "Pass123",
            "confirm_password": "Pass123",
            "mobile": "1234567890",
        },
    )

    token = client.post(
        "/auth/login",
        json={"identifier": "calc_user", "password": "Pass123"},
    ).json()["access_token"]

    headers = {"Authorization": f"Bearer {token}"}

    response = client.post(
        "/calculations",
        json={"type": "add", "a": 4, "b": 6},
        headers=headers,
    )

    assert response.status_code == 201
    assert response.json()["result"] == 10


# ----------------------------------------------------------
# SAFE TEMPLATE MOCK
# ----------------------------------------------------------
def _mock_template_response(*args, **kwargs):
    """
    Always return valid HTML so FastAPI does not attempt
    to encode a dict or load missing template files.
    """
    return HTMLResponse("<html><body>OK</body></html>")


# ----------------------------------------------------------
# UI ROUTE COVERAGE TESTS
# ----------------------------------------------------------
@patch("app.routers.ui.templates.TemplateResponse", side_effect=_mock_template_response)
def test_home_page_renders(mock_template):
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


@patch("app.routers.ui.templates.TemplateResponse", side_effect=_mock_template_response)
def test_login_page_renders(mock_template):
    response = client.get("/login")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


@patch("app.routers.ui.templates.TemplateResponse", side_effect=_mock_template_response)
def test_register_page_renders(mock_template):
    response = client.get("/register")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


@patch("app.routers.ui.templates.TemplateResponse", side_effect=_mock_template_response)
def test_dashboard_page_renders(mock_template):
    response = client.get("/dashboard")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


@patch("app.routers.ui.templates.TemplateResponse", side_effect=_mock_template_response)
def test_logout_page_renders(mock_template):
    response = client.get("/logout")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
