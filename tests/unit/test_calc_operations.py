# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment-Final: Unit Tests for Arithmetic Operations
# File: tests/unit/test_calc_operations.py
# ----------------------------------------------------------
# Description:
# Unit tests verifying correctness of arithmetic operations.
#
# Percentage definition (FINAL & CANONICAL):
#   percentage(a, b) = (a / b) * 100
#   → "What percent is a out of b"
#
# ----------------------------------------------------------

import pytest

from app.operations.calc_operations import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulus,
    percentage,
    AddOperation,
    SubtractOperation,
    MultiplyOperation,
    DivideOperation,
    PowerOperation,
    ModulusOperation,
    PercentageOperation,
)

# ----------------------------------------------------------
# FUNCTION-BASED OPERATION TESTS
# ----------------------------------------------------------

def test_power():
    """Verify power(a, b) correctly computes exponentiation."""
    assert power(2, 3) == 8.0
    assert power(5, 0) == 1.0
    assert power(9, 0.5) == 3.0
    assert power(2, -1) == 0.5


def test_modulus():
    """Verify modulus(a, b) returns correct remainder."""
    assert modulus(10, 3) == 1.0
    assert modulus(25, 7) == 4.0
    assert modulus(5, 2) == 1.0


def test_modulus_zero_error():
    """Modulus by zero must raise ValueError."""
    with pytest.raises(ValueError, match="Modulus by zero"):
        modulus(10, 0)


def test_percentage():
    """
    Verify percentage(a, b) computes (a / b) * 100.
    """
    assert percentage(4, 20) == 20.0          # 4 out of 20 = 20%
    assert percentage(50, 200) == 25.0        # 50 out of 200 = 25%
    assert percentage(1, 4) == 25.0           # 1 out of 4 = 25%
    assert percentage(0, 100) == 0.0          # 0 out of anything = 0%


def test_percentage_divide_by_zero():
    """Percentage division by zero must raise ValueError."""
    with pytest.raises(ValueError, match="Division by zero"):
        percentage(10, 0)

# ----------------------------------------------------------
# CLASS-BASED OPERATION TESTS
# ----------------------------------------------------------

def test_power_operation_compute():
    """PowerOperation.compute() matches function behavior."""
    op = PowerOperation(2, 4)
    assert op.compute() == 16.0


def test_modulus_operation_compute():
    """ModulusOperation.compute() produces correct remainder."""
    op = ModulusOperation(10, 4)
    assert op.compute() == 2.0


def test_modulus_operation_zero_error():
    """ModulusOperation must raise error on b = 0."""
    op = ModulusOperation(10, 0)
    with pytest.raises(ValueError, match="Modulus by zero"):
        op.compute()


def test_percentage_operation_compute():
    """PercentageOperation.compute() follows (a / b) * 100."""
    op = PercentageOperation(4, 20)
    assert op.compute() == 20.0
