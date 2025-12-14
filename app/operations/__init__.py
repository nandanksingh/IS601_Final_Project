# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Arithmetic Operations Package
# File: app/operations/__init__.py
# ----------------------------------------------------------
# Description:
# Provides all arithmetic operations used across the project:
#   • Basic: add, subtract, multiply, divide
#   • Advanced: power, modulus, percentage
#
# These functions are imported by:
#   • Unit tests (test_calculator.py)
#   • CalculationFactory
#   • Calculation CRUD routes
#
# This file re-exports operations so tests can import:
#   from app.operations import add, power, percentage
# ----------------------------------------------------------

from .calc_operations import (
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

__all__ = [
    # function exports
    "add",
    "subtract",
    "multiply",
    "divide",
    "power",
    "modulus",
    "percentage",

    # class exports
    "AddOperation",
    "SubtractOperation",
    "MultiplyOperation",
    "DivideOperation",
    "PowerOperation",
    "ModulusOperation",
    "PercentageOperation",
]
