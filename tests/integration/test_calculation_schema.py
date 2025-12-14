# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Calculation Schema Tests
# File: tests/integration/test_calculation_schema.py
# ----------------------------------------------------------
# Description:
# Integration-level tests for Pydantic calculation schemas.
#
# Percentage Definition (FINAL):
#   percentage(a, b) = (a / b) * 100
#
# These tests verify that CalculationCreate and CalculationRead:
#   • Validate allowed operation types (including advanced: power,
#     modulus, percentage)
#   • Auto-compute correct results via model_validator
#   • Reject invalid operation names and invalid numeric inputs
#   • Enforce divide-by-zero and modulus-by-zero restrictions
#   • Correctly serialize structured fields in CalculationRead
# ----------------------------------------------------------

import pytest
from pydantic import ValidationError
from app.schemas.cal_schemas import CalculationCreate, CalculationRead


# ----------------------------------------------------------
# VALID CALCULATIONS — AUTO RESULT COMPUTATION
# ----------------------------------------------------------
def test_create_schema_add():
    """Schema should auto-compute result for addition."""
    s = CalculationCreate(type="add", a=3, b=5)
    assert s.result == 8
    assert s.type == "add"


def test_create_schema_power():
    """Schema should auto-compute exponentiation (a ** b)."""
    s = CalculationCreate(type="power", a=2, b=4)
    assert s.result == 16


def test_create_schema_modulus():
    """Schema should auto-compute modulus (a % b)."""
    s = CalculationCreate(type="modulus", a=10, b=3)
    assert s.result == 1


def test_create_schema_percentage():
    """
    Schema should auto-compute percentage:
        (a / b) * 100
    Example:
        4 is 20% of 20
    """
    s = CalculationCreate(type="percentage", a=4, b=20)
    assert s.result == 20.0


# ----------------------------------------------------------
# INVALID TYPES MUST RAISE VALIDATION ERROR
# ----------------------------------------------------------
def test_invalid_operation_type():
    """Unknown operation types must raise ValidationError."""
    with pytest.raises(ValidationError):
        CalculationCreate(type="not_a_real_op", a=2, b=2)


# ----------------------------------------------------------
# ZERO-ERROR VALIDATION — PROTECT AGAINST INVALID INPUT
# ----------------------------------------------------------
def test_divide_by_zero_invalid():
    """Divide-by-zero must fail schema validation."""
    with pytest.raises(ValidationError):
        CalculationCreate(type="divide", a=10, b=0)


def test_modulus_by_zero_invalid():
    """Modulus-by-zero must raise ValidationError."""
    with pytest.raises(ValidationError):
        CalculationCreate(type="modulus", a=10, b=0)


def test_percentage_by_zero_invalid():
    """Percentage with b=0 must raise ValidationError."""
    with pytest.raises(ValidationError):
        CalculationCreate(type="percentage", a=10, b=0)


# ----------------------------------------------------------
# READ SCHEMA — STRUCTURED OUTPUT VALIDATION
# ----------------------------------------------------------
def test_read_schema_values():
    """CalculationRead must preserve all field values correctly."""
    read = CalculationRead(
        id=1,
        type="power",
        a=2,
        b=3,
        result=8,
        user_id=7,
    )

    assert read.id == 1
    assert read.type == "power"
    assert read.a == 2
    assert read.b == 3
    assert read.result == 8
    assert read.user_id == 7
