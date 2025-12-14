# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Calculation BREAD Integration Tests
# File: tests/integration/test_calculations.py
# ----------------------------------------------------------
# Description:
# Complete integration test suite for Calculation routes,
# validating all BREAD operations:
#
#   • Create  (POST /calculations)
#   • List    (GET /calculations)
#   • Read    (GET /calculations/{id})
#   • Update  (PUT /calculations/{id})
#   • Delete  (DELETE /calculations/{id})
#
# Percentage Definition (FINAL):
#   percentage(a, b) = (a / b) * 100
#
# Ensures calculation logic, validation, routing, and DB
# integration all work together correctly.
# ----------------------------------------------------------

import uuid
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# ----------------------------------------------------------
# AUTH HELPERS
# ----------------------------------------------------------
def register_and_login():
    unique = uuid.uuid4().hex[:8]

    registration_payload = {
        "first_name": "Calc",
        "last_name": "User",
        "username": f"calc_{unique}",
        "email": f"calc_{unique}@example.com",
        "mobile": "9876543210",
        "password": "Pass123A",
        "confirm_password": "Pass123A",
    }

    client.post("/auth/register", json=registration_payload)

    login_res = client.post(
        "/auth/login",
        json={
            "identifier": registration_payload["email"],
            "password": "Pass123A",
        },
    )

    token = login_res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


# ----------------------------------------------------------
# Helper: Normalize FastAPI error detail
# ----------------------------------------------------------
def _extract_error_detail(response):
    detail = response.json().get("detail")

    if isinstance(detail, list):
        return " ".join(str(item.get("msg", "")) for item in detail).lower()

    return str(detail).lower()


# ----------------------------------------------------------
# CREATE — BASIC ADD
# ----------------------------------------------------------
def test_create_add():
    headers = register_and_login()

    res = client.post(
        "/calculations",
        json={"type": "add", "a": 5, "b": 7},
        headers=headers,
    )

    assert res.status_code == 201
    data = res.json()
    assert data["result"] == 12
    assert "id" in data


# ----------------------------------------------------------
# CREATE — Advanced Operations
# ----------------------------------------------------------
def test_create_power():
    headers = register_and_login()

    res = client.post(
        "/calculations",
        json={"type": "power", "a": 2, "b": 5},
        headers=headers,
    )

    assert res.status_code == 201
    assert res.json()["result"] == 32


def test_create_modulus():
    headers = register_and_login()

    res = client.post(
        "/calculations",
        json={"type": "modulus", "a": 10, "b": 3},
        headers=headers,
    )

    assert res.status_code == 201
    assert res.json()["result"] == 1


def test_create_percentage():
    """
    Percentage: (a / b) * 100
    Example: 4 is 20% of 20
    """
    headers = register_and_login()

    res = client.post(
        "/calculations",
        json={"type": "percentage", "a": 4, "b": 20},
        headers=headers,
    )

    assert res.status_code == 201
    assert res.json()["result"] == 20.0


# ----------------------------------------------------------
# LIST
# ----------------------------------------------------------
def test_list_calculations():
    headers = register_and_login()

    client.post(
        "/calculations",
        json={"type": "multiply", "a": 3, "b": 4},
        headers=headers,
    )

    res = client.get("/calculations", headers=headers)
    assert res.status_code == 200
    items = res.json()
    assert isinstance(items, list)
    assert len(items) >= 1


# ----------------------------------------------------------
# READ
# ----------------------------------------------------------
def test_read_calculation():
    headers = register_and_login()

    create_res = client.post(
        "/calculations",
        json={"type": "subtract", "a": 20, "b": 3},
        headers=headers,
    )
    calc_id = create_res.json()["id"]

    read_res = client.get(f"/calculations/{calc_id}", headers=headers)
    assert read_res.status_code == 200
    assert read_res.json()["id"] == calc_id


# ----------------------------------------------------------
# UPDATE
# ----------------------------------------------------------
def test_update_calculation():
    headers = register_and_login()

    create_res = client.post(
        "/calculations",
        json={"type": "add", "a": 1, "b": 1},
        headers=headers,
    )
    calc_id = create_res.json()["id"]

    update_res = client.put(
        f"/calculations/{calc_id}",
        headers=headers,
        json={"type": "multiply", "a": 10, "b": 5},
    )

    assert update_res.status_code == 200
    updated = update_res.json()
    assert updated["a"] == 10
    assert updated["b"] == 5
    assert updated["result"] == 50


# ----------------------------------------------------------
# DELETE
# ----------------------------------------------------------
def test_delete_calculation():
    headers = register_and_login()

    create_res = client.post(
        "/calculations",
        json={"type": "divide", "a": 10, "b": 2},
        headers=headers,
    )
    calc_id = create_res.json()["id"]

    del_res = client.delete(f"/calculations/{calc_id}", headers=headers)
    assert del_res.status_code == 204


# ----------------------------------------------------------
# ERROR — Divide-by-zero
# ----------------------------------------------------------
def test_divide_by_zero_error():
    headers = register_and_login()

    res = client.post(
        "/calculations",
        json={"type": "divide", "a": 10, "b": 0},
        headers=headers,
    )

    assert res.status_code == 422
    assert "zero" in _extract_error_detail(res)


# ----------------------------------------------------------
# ERROR — Modulus-by-zero
# ----------------------------------------------------------
def test_modulus_by_zero_error():
    headers = register_and_login()

    res = client.post(
        "/calculations",
        json={"type": "modulus", "a": 10, "b": 0},
        headers=headers,
    )

    assert res.status_code == 422
    assert "zero" in _extract_error_detail(res)
