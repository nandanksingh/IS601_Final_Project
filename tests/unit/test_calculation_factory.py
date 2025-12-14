# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Calculation Factory Unit Tests
# File: tests/unit/test_calculation_factory.py
# ----------------------------------------------------------
# Description:
# Unit tests for the CalculationFactory, validating creation
# of arithmetic operation objects with operands bound at
# instantiation time.
#
# Percentage Definition (FINAL):
#   percentage(a, b) = (a / b) * 100
#
# Ensures:
#   • Correct resolution of operation names & synonyms
#   • Support for advanced operations (power, modulus, percentage)
#   • compute() returns correct numeric results
#   • Modulus-by-zero raises ValueError
#   • Invalid operation types fail cleanly
# ----------------------------------------------------------

import pytest
from app.factory.calculation_factory import CalculationFactory


# ----------------------------------------------------------
# Synonym Resolution + Correct Compute Results
# ----------------------------------------------------------
@pytest.mark.parametrize(
    "calc_type, a, b, expected",
    [
        # ----- Power Variants -----
        ("power", 2, 5, 32),
        ("exp", 2, 5, 32),
        ("exponent", 2, 5, 32),

        # ----- Modulus Variants -----
        ("modulus", 10, 3, 1),
        ("mod", 10, 3, 1),
        ("remainder", 10, 3, 1),

        # ----- Percentage Variants -----
        ("percentage", 50, 20, 250),   # (50 / 20) * 100
        ("percent", 50, 20, 250),
        ("pct", 50, 20, 250),
    ],
)
def test_factory_new_operations(calc_type, a, b, expected):
    """
    Factory.create(type, a, b) should correctly resolve synonyms
    and return an instantiated operation object whose compute()
    method produces the expected result.
    """
    op = CalculationFactory.create(calc_type, a, b)
    assert op.compute() == expected


# ----------------------------------------------------------
# Zero-Modulus Error Handling
# ----------------------------------------------------------
def test_factory_modulus_zero():
    """
    modulus(a, b) must raise ValueError when b == 0.
    """
    op = CalculationFactory.create("modulus", 10, 0)
    with pytest.raises(ValueError, match="Modulus by zero"):
        op.compute()


# ----------------------------------------------------------
# Unsupported Operation Types
# ----------------------------------------------------------
@pytest.mark.parametrize("invalid", ["", "unknown", "%", "   ", None])
def test_factory_invalid_operation(invalid):
    """
    Unsupported, empty, or invalid operation types must fail.
    Accept ValueError or AttributeError for defensive robustness.
    """
    with pytest.raises((ValueError, AttributeError)):
        CalculationFactory.create(invalid, 1, 1)
