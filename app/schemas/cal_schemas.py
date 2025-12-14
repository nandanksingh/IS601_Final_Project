# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Calculation Schemas (Extended Operations)
# File: app/schemas/cal_schemas.py
# ----------------------------------------------------------
# Description:
# Updated Pydantic schemas to support extended operations:
#   • power
#   • modulus
#   • percentage  → defined as (a / b) * 100
#
# Includes:
#   • Operation validation
#   • Zero-division/modulus protection
#   • Automatic result computation (server-side)
#
# Fully aligned with calc_operations.py and UI/E2E expectations.
# ----------------------------------------------------------

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, field_validator, model_validator, ValidationInfo


# ----------------------------------------------------------
# Allowed operation types (EXTENDED)
# ----------------------------------------------------------
ALLOWED_TYPES = {
    "add",
    "subtract",
    "multiply",
    "divide",
    "power",
    "modulus",
    "percentage",
}


# ----------------------------------------------------------
# Calculation Create Schema
# ----------------------------------------------------------
class CalculationCreate(BaseModel):
    type: str
    a: float
    b: float
    result: Optional[float] = None

    # Validate operation name
    @field_validator("type")
    def validate_type(cls, v: str) -> str:
        v = v.lower().strip()
        if v not in ALLOWED_TYPES:
            raise ValueError("Unsupported calculation type")
        return v

    # Validate zero-edge cases for divide/modulus/percentage
    @field_validator("b")
    def validate_zero_edge_cases(cls, b: float, info: ValidationInfo):
        op = (info.data.get("type") or "").strip().lower()

        if op in ("divide", "percentage") and b == 0:
            raise ValueError("Division by zero")

        if op == "modulus" and b == 0:
            raise ValueError("Modulus by zero")

        return b

    # Automatic result computation
    @model_validator(mode="after")
    def compute_result(self):
        match self.type:
            case "add":
                self.result = self.a + self.b

            case "subtract":
                self.result = self.a - self.b

            case "multiply":
                self.result = self.a * self.b

            case "divide":
                self.result = self.a / self.b

            case "power":
                self.result = self.a ** self.b

            case "modulus":
                self.result = self.a % self.b

            case "percentage":
                # CORRECT FORMULA:
                # "What percent is A of B?" → (a / b) * 100
                self.result = (self.a / self.b) * 100

        return self


# ----------------------------------------------------------
# Calculation Read Schema
# ----------------------------------------------------------
class CalculationRead(BaseModel):
    id: int
    type: str
    a: float
    b: float
    result: float
    user_id: int
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class CalculationDBRead(CalculationRead):
    pass
