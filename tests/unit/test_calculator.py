# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Arithmetic Utility Unit Tests
# File: tests/unit/test_calculator.py
# ----------------------------------------------------------
# Description:
# Tests the arithmetic helper functions exposed via
# app/operations/__init__.py.
#
# Percentage Definition (FINAL):
#   percentage(a, b) = (a / b) * 100
#
# Ensures:
#   • Correct mathematical output
#   • Zero-division safeguards
#   • Non-numeric input validation
#   • Float coercion and consistent result formatting
# ----------------------------------------------------------

import pytest
from app.operations import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulus,
    percentage,
)


# ----------------------------------------------------------
# Basic arithmetic tests
# ----------------------------------------------------------
@pytest.mark.parametrize("a, b, expected", [
    (3, 5, 8),
    (0, 0, 0),
    (-2, 6, 4),
])
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (10, 4, 6),
    (-3, -2, -1),
])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 6),
    (0, 7, 0),
])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


# ----------------------------------------------------------
# Division tests
# ----------------------------------------------------------
@pytest.mark.parametrize("a, b, expected", [
    (8, 2, 4.0),
    (-9, 3, -3.0),
])
def test_divide(a, b, expected):
    assert divide(a, b) == expected


def test_divide_zero():
    with pytest.raises(ValueError, match="Division by zero"):
        divide(10, 0)


# ----------------------------------------------------------
# Advanced operation tests
# ----------------------------------------------------------
def test_power():
    assert power(3, 3) == 27
    assert power(4, 0.5) == 2.0


def test_modulus():
    assert modulus(10, 3) == 1


def test_modulus_zero():
    with pytest.raises(ValueError, match="Modulus by zero"):
        modulus(10, 0)


def test_percentage():
    """
    Percentage defined as: (a / b) * 100
    """
    assert percentage(4, 20) == 20.0      # 4 is 20% of 20
    assert percentage(50, 200) == 25.0    # 50 is 25% of 200
    assert percentage(1, 4) == 25.0       # 1 is 25% of 4


# ----------------------------------------------------------
# Invalid input validation tests
# ----------------------------------------------------------
@pytest.mark.parametrize("func, a, b", [
    (add, "x", 5),
    (subtract, 3, None),
    (multiply, [1, 2], 4),
    (divide, 5, "xyz"),
    (power, {}, 2),
    (modulus, 5, "%%%"),
    (percentage, "abc", 5),
])
def test_invalid_numeric_inputs(func, a, b):
    with pytest.raises(ValueError, match="Input must be numeric"):
        func(a, b)
