# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Reports API Integration Tests
# File: tests/integration/test_reports.py
# ----------------------------------------------------------
# Description:
# Validates backend reporting endpoint `/reports/summary`.
# Confirms correct aggregation of:
#   • total calculations
#   • per-operation counts
#   • average operand values
# Requires authenticated user and uses real DB state.
# ----------------------------------------------------------

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# ----------------------------------------------------------
# Helper: Register + Login
# ----------------------------------------------------------

def register_user():
    client.post(
        "/auth/register",
        json={
            "first_name": "Report",
            "last_name": "Tester",
            "username": "report_user",
            "email": "report@ex.com",
            "mobile": "1234567890",
            "password": "TestPass123",
            "confirm_password": "TestPass123",
        },
    )


def get_token():
    register_user()
    res = client.post(
        "/auth/login",
        json={"identifier": "report@ex.com", "password": "TestPass123"},
    )
    return res.json()["access_token"]


def auth_header():
    return {"Authorization": f"Bearer {get_token()}"}


# ----------------------------------------------------------
# Integration Test Cases
# ----------------------------------------------------------

def test_report_summary_basic_flow():
    headers = auth_header()

    # Create test calculations
    client.post("/calculations", headers=headers, json={"type": "add", "a": 5, "b": 2})
    client.post("/calculations", headers=headers, json={"type": "multiply", "a": 10, "b": 4})
    client.post("/calculations", headers=headers, json={"type": "subtract", "a": 7, "b": 3})

    # Call the summary endpoint
    res = client.get("/reports/summary", headers=headers)
    assert res.status_code == 200

    summary = res.json()

    # Total count
    assert summary["total"] == 3

    # By-type accuracy
    assert summary["by_type"]["add"] == 1
    assert summary["by_type"]["multiply"] == 1
    assert summary["by_type"]["subtract"] == 1

    # Avg operands
    assert summary["avg_a"] == (5 + 10 + 7) / 3
    assert summary["avg_b"] == (2 + 4 + 3) / 3


def test_report_contains_all_operations_keys_even_zero():
    headers = auth_header()

    res = client.get("/reports/summary", headers=headers)
    body = res.json()

    # Endpoint guarantees these operations exist in dictionary:
    expected_ops = [
        "add", "subtract", "multiply", "divide",
        "power", "modulus", "percentage"
    ]

    for op in expected_ops:
        assert op in body["by_type"]  # must exist even if count = 0
