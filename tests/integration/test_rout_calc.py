# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Calculation Route Integration Tests
# File: tests/integration/test_rout_calc.py
# ----------------------------------------------------------
# Description:
# Full coverage integration tests for /calculations routes.
# Covers success + failure paths to reach 100% route coverage.
# ----------------------------------------------------------

import uuid
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# ----------------------------------------------------------
# Helper: Register + Login User
# ----------------------------------------------------------
def register_and_login_user():
    unique = uuid.uuid4().hex[:8]

    payload = {
        "first_name": "Test",
        "last_name": "User",
        "username": f"calc_{unique}",
        "email": f"calc_{unique}@example.com",
        "password": "Pass123",
        "confirm_password": "Pass123",
        "mobile": "9876543210",
    }

    client.post("/auth/register", json=payload)

    token = client.post(
        "/auth/login",
        json={"identifier": payload["email"], "password": "Pass123"},
    ).json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


# ----------------------------------------------------------
# SUCCESS PATHS
# ----------------------------------------------------------
def test_create_and_read_calculation_add():
    headers = register_and_login_user()

    res = client.post(
        "/calculations",
        json={"type": "add", "a": 5, "b": 3},
        headers=headers,
    )
    assert res.status_code == 201
    calc_id = res.json()["id"]

    read = client.get(f"/calculations/{calc_id}", headers=headers)
    assert read.status_code == 200
    assert read.json()["result"] == 8


def test_percentage_route():
    headers = register_and_login_user()

    res = client.post(
        "/calculations",
        json={"type": "percentage", "a": 4, "b": 20},
        headers=headers,
    )
    assert res.status_code == 201
    assert res.json()["result"] == 20.0


# ----------------------------------------------------------
# ERROR PATHS (FOR COVERAGE)
# ----------------------------------------------------------
def test_read_calculation_not_found():
    headers = register_and_login_user()

    res = client.get("/calculations/999999", headers=headers)
    assert res.status_code == 404
    assert "not found" in res.json()["detail"].lower()


def test_update_calculation_not_found():
    headers = register_and_login_user()

    res = client.put(
        "/calculations/999999",
        headers=headers,
        json={"type": "add", "a": 1, "b": 1},
    )

    assert res.status_code == 404
    assert "not found" in res.json()["detail"].lower()


def test_delete_calculation_not_found():
    headers = register_and_login_user()

    res = client.delete("/calculations/999999", headers=headers)
    assert res.status_code == 404
    assert "not found" in res.json()["detail"].lower()


def test_compute_result_value_error():
    """
    Forces compute_result() to raise ValueError via factory
    → must be converted into HTTP 422
    """
    headers = register_and_login_user()

    res = client.post(
        "/calculations",
        json={"type": "percentage", "a": 10, "b": 0},
        headers=headers,
    )

    assert res.status_code == 422
    assert "zero" in str(res.json()["detail"]).lower()
