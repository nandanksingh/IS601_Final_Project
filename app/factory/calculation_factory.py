# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Extended Calculation Factory
# File: app/factory/calculation_factory.py
# ----------------------------------------------------------
# Description:
# This module implements the CalculationFactory responsible for
# mapping user-provided operation names such as add, modulus,
# power, and percentage to their corresponding arithmetic
# operation classes.
#
# The factory:
#   - Normalizes operation names (lowercase and strip)
#   - Supports multiple synonyms for each operation
#   - Returns fully instantiated operation objects
#   - Ensures consistent mapping across UI, API, and database
#
# The factory does not compute results.
# All arithmetic operations are implemented inside:
#   app/operations/calc_operations.py
#
# This ensures a clean and testable architecture.
# ----------------------------------------------------------

from app.operations.calc_operations import (
    AddOperation,
    SubtractOperation,
    MultiplyOperation,
    DivideOperation,
    PowerOperation,
    ModulusOperation,
    PercentageOperation,
)

# ----------------------------------------------------------
# Operation Synonym Map
# ----------------------------------------------------------
# Keys represent normalized user input strings.
# Values represent operation classes that implement compute(a, b).
#
# All synonyms are centralized here to provide a single source
# of truth for mapping string operations to computation logic.
# ----------------------------------------------------------

OPERATION_MAP: dict[str, type] = {
    # Addition
    "add": AddOperation,
    "addition": AddOperation,
    "plus": AddOperation,

    # Subtraction
    "subtract": SubtractOperation,
    "sub": SubtractOperation,
    "minus": SubtractOperation,

    # Multiplication
    "multiply": MultiplyOperation,
    "mul": MultiplyOperation,
    "times": MultiplyOperation,

    # Division
    "divide": DivideOperation,
    "division": DivideOperation,
    "div": DivideOperation,

    # Power
    "power": PowerOperation,
    "exp": PowerOperation,
    "exponent": PowerOperation,

    # Modulus
    "modulus": ModulusOperation,
    "mod": ModulusOperation,
    "remainder": ModulusOperation,

    # Percentage
    "percentage": PercentageOperation,
    "percent": PercentageOperation,
    "pct": PercentageOperation,
}

# ----------------------------------------------------------
# Factory Class
# ----------------------------------------------------------
class CalculationFactory:
    """
    The CalculationFactory converts a raw operation name into
    an instantiated operation object.

    Responsibilities:
    - Normalize operation name input
    - Validate that the operation is supported
    - Look up the corresponding class
    - Instantiate it with operands a and b
    - Return an object ready to compute results

    Example:
        op = CalculationFactory.create("modulus", 10, 3)
        result = op.compute()  # returns 1

    This cleanly separates operation lookup from core arithmetic.
    """

    @classmethod
    def create(cls, op_type: str, a: float, b: float):
        """
        Create and return an instantiated operation object.

        Parameters:
        - op_type: the operation string (may include synonyms)
        - a: operand A
        - b: operand B

        Returns:
        - Instance of the appropriate operation class

        Raises:
        - ValueError if the operation name is unsupported
        """

        # Normalize string
        key = op_type.strip().lower()

        # Validate existence
        if key not in OPERATION_MAP:
            raise ValueError(f"Unsupported calculation type: {op_type}")

        # Identify class
        operation_class = OPERATION_MAP[key]

        # Instantiate and return
        return operation_class(a, b)


# ----------------------------------------------------------
# Public Exports
# ----------------------------------------------------------
__all__ = ["CalculationFactory"]
