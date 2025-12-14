# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Extended Arithmetic Operations Module
# File: app/operations/calc_operations.py
# ----------------------------------------------------------
# Description:
# Defines all arithmetic operations used across the application.
#
# Includes:
#   • Function-based arithmetic operations
#   • Class-based operation objects used by the CalculationFactory
#
# New operations added for the final project:
#   • power(a, b)
#   • modulus(a, b)
#   • percentage(a, b)   → defined as (a / b) * 100
#
# All operations follow strict numeric validation and raise
# predictable errors for invalid inputs (e.g., divide by zero).
# ----------------------------------------------------------

from typing import Union

# Numeric types allowed for all operations
Number = Union[int, float]


# ----------------------------------------------------------
# Shared validator (ensures numeric input)
# ----------------------------------------------------------
def _validate(value: Number) -> float:
    """Ensure input is numeric and return as float."""
    if not isinstance(value, (int, float)):
        raise ValueError("Input must be numeric.")
    return float(value)


# ----------------------------------------------------------
# FUNCTION-BASED OPERATIONS (core logic)
# ----------------------------------------------------------
def add(a: Number, b: Number) -> float:
    a, b = _validate(a), _validate(b)
    return a + b


def subtract(a: Number, b: Number) -> float:
    a, b = _validate(a), _validate(b)
    return a - b


def multiply(a: Number, b: Number) -> float:
    a, b = _validate(a), _validate(b)
    return a * b


def divide(a: Number, b: Number) -> float:
    a, b = _validate(a), _validate(b)
    if b == 0:
        raise ValueError("Division by zero")
    return a / b


# ----------------------------------------------------------
# NEW FUNCTION-BASED OPERATIONS
# ----------------------------------------------------------
def power(a: Number, b: Number) -> float:
    """Compute a raised to power b."""
    a, b = _validate(a), _validate(b)
    return a ** b


def modulus(a: Number, b: Number) -> float:
    """Compute a % b with zero-check."""
    a, b = _validate(a), _validate(b)
    if b == 0:
        raise ValueError("Modulus by zero")
    return a % b


def percentage(a: Number, b: Number) -> float:
    """
    Compute (a / b) * 100 to find what percent A is of B.
    
    Example:
        a = 5, b = 15 → (5 / 15) * 100 = 33.33%
    """
    a, b = _validate(a), _validate(b)
    if b == 0:
        raise ValueError("Division by zero")
    return (a / b) * 100.0


# ----------------------------------------------------------
# CLASS-BASED OPERATIONS (used by CalculationFactory)
# ----------------------------------------------------------
class AddOperation:
    def __init__(self, a: Number, b: Number):
        self.a = a
        self.b = b

    def compute(self) -> float:
        return add(self.a, self.b)


class SubtractOperation:
    def __init__(self, a: Number, b: Number):
        self.a = a
        self.b = b

    def compute(self) -> float:
        return subtract(self.a, self.b)


class MultiplyOperation:
    def __init__(self, a: Number, b: Number):
        self.a = a
        self.b = b

    def compute(self) -> float:
        return multiply(self.a, self.b)


class DivideOperation:
    def __init__(self, a: Number, b: Number):
        self.a = a
        self.b = b

    def compute(self) -> float:
        return divide(self.a, self.b)


class PowerOperation:
    def __init__(self, a: Number, b: Number):
        self.a = a
        self.b = b

    def compute(self) -> float:
        return power(self.a, self.b)


class ModulusOperation:
    def __init__(self, a: Number, b: Number):
        self.a = a
        self.b = b

    def compute(self) -> float:
        return modulus(self.a, self.b)


class PercentageOperation:
    """
    Percentage defined as: (a / b) * 100.
    """
    def __init__(self, a: Number, b: Number):
        self.a = a
        self.b = b

    def compute(self) -> float:
        return percentage(self.a, self.b)


# ----------------------------------------------------------
# Exported names
# ----------------------------------------------------------
__all__ = [
    # Functions
    "add",
    "subtract",
    "multiply",
    "divide",
    "power",
    "modulus",
    "percentage",

    # Classes
    "AddOperation",
    "SubtractOperation",
    "MultiplyOperation",
    "DivideOperation",
    "PowerOperation",
    "ModulusOperation",
    "PercentageOperation",
]
