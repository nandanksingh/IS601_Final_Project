# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment-14: Calculation CRUD Routes
# File: app/routers/calc.py
# ----------------------------------------------------------
# Description:
# Provides authenticated CRUD routes for arithmetic calculations.
# Each calculation is associated with a single logged-in user.
# Supports creation, retrieval, update, and removal of records.
# Ensures user-level data isolation using JWT authentication.
# Calculates and stores results based on provided operands.
# ----------------------------------------------------------

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.models.cal_models import Calculation
from app.schemas.cal_schemas import CalculationCreate, CalculationRead
from app.database.dbase import get_db
from app.auth.dependencies import get_current_user

# Router for all calculation-related endpoints
router = APIRouter(prefix="/calculations", tags=["Calculations"])


# ----------------------------------------------------------
# Helper function to compute arithmetic results
# ----------------------------------------------------------
def compute_result(calc_type: str, a: float, b: float) -> float:
    """
    Computes the arithmetic result based on operation type
    and input operands.
    """
    calc_type = calc_type.strip().lower()

    # Addition operation
    if calc_type == "add":
        return a + b

    # Subtraction operation
    if calc_type == "subtract":
        return a - b

    # Multiplication operation
    if calc_type == "multiply":
        return a * b

    # Division operation with zero check
    if calc_type == "divide":
        if b == 0:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Division by zero"
            )
        return a / b

    # Unsupported operation
    raise HTTPException(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        detail="Invalid operation type"
    )


# ----------------------------------------------------------
# ADD: Create a new calculation
# ----------------------------------------------------------
@router.post("", response_model=CalculationRead, status_code=status.HTTP_201_CREATED)
def create_calculation(
    payload: CalculationCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Creates a new calculation record for the authenticated user.
    """

    # Compute result using provided operation and operands
    result = compute_result(payload.type, payload.a, payload.b)

    # Create calculation ORM object
    calc = Calculation(
        type=payload.type,
        a=payload.a,
        b=payload.b,
        result=result,
        user_id=user.id,
    )

    # Persist calculation to database
    db.add(calc)
    db.commit()
    db.refresh(calc)

    return calc


# ----------------------------------------------------------
# BROWSE: List all calculations for the user
# ----------------------------------------------------------
@router.get("", response_model=list[CalculationRead])
def list_calculations(
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Returns all calculations belonging to the logged-in user.
    """

    return (
        db.query(Calculation)
        .filter(Calculation.user_id == user.id)
        .order_by(Calculation.created_at.desc())
        .all()
    )


# ----------------------------------------------------------
# READ: Retrieve a calculation by ID
# ----------------------------------------------------------
@router.get("/{calc_id}", response_model=CalculationRead)
def read_calculation(
    calc_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Retrieves a specific calculation owned by the user.
    """

    calc = (
        db.query(Calculation)
        .filter(
            Calculation.id == calc_id,
            Calculation.user_id == user.id
        )
        .first()
    )

    if not calc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found"
        )

    return calc


# ----------------------------------------------------------
# EDIT: Update an existing calculation
# ----------------------------------------------------------
@router.put("/{calc_id}", response_model=CalculationRead)
def update_calculation(
    calc_id: int,
    payload: CalculationCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Updates operands and operation for an existing calculation.
    """

    calc = (
        db.query(Calculation)
        .filter(
            Calculation.id == calc_id,
            Calculation.user_id == user.id
        )
        .first()
    )

    if not calc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found"
        )

    # Update calculation fields
    calc.type = payload.type
    calc.a = payload.a
    calc.b = payload.b
    calc.result = compute_result(payload.type, payload.a, payload.b)

    db.commit()
    db.refresh(calc)

    return calc


# ----------------------------------------------------------
# DELETE: Remove a calculation
# ----------------------------------------------------------
@router.delete("/{calc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_calculation(
    calc_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Deletes a calculation owned by the authenticated user.
    """

    calc = (
        db.query(Calculation)
        .filter(
            Calculation.id == calc_id,
            Calculation.user_id == user.id
        )
        .first()
    )

    if not calc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found"
        )

    db.delete(calc)
    db.commit()
