# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Calculation CRUD Routes (Extended Operations)
# File: app/routers/calc.py
# ----------------------------------------------------------
# Description:
# CRUD routes for all arithmetic operations including:
#   • add, subtract, multiply, divide
#   • power, modulus, percentage  → (a / b) * 100
#
# Uses:
#   • CalculationCreate (validation + auto result)
#   • CalculationFactory (unified operation execution)
#   • SQLAlchemy persistence
#   • JWT authentication for user scoping
# ----------------------------------------------------------

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.models.cal_models import Calculation
from app.schemas.cal_schemas import CalculationCreate, CalculationRead
from app.database.dbase import get_db
from app.auth.dependencies import get_current_user
from app.factory.calculation_factory import CalculationFactory

router = APIRouter(prefix="/calculations", tags=["Calculations"])


# ----------------------------------------------------------
# Helper: Compute result via factory
# ----------------------------------------------------------
def compute_result(calc_type: str, a: float, b: float) -> float:
    """
    Computes the result using CalculationFactory.
    Ensures consistent logic for all operations across:
    • UI
    • API routes
    • Reports
    """
    try:
        op = CalculationFactory.create(calc_type, a, b)
        return op.compute()
    except ValueError as ex:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(ex),
        )


# ----------------------------------------------------------
# CREATE a new calculation
# ----------------------------------------------------------
@router.post("", response_model=CalculationRead, status_code=status.HTTP_201_CREATED)
def create_calculation(
    payload: CalculationCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    result = compute_result(payload.type, payload.a, payload.b)

    calc = Calculation(
        type=payload.type,
        a=payload.a,
        b=payload.b,
        result=result,
        user_id=user.id,
    )

    db.add(calc)
    db.commit()
    db.refresh(calc)
    return calc


# ----------------------------------------------------------
# LIST all user calculations
# ----------------------------------------------------------
@router.get("", response_model=list[CalculationRead])
def list_calculations(
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return (
        db.query(Calculation)
        .filter(Calculation.user_id == user.id)
        .order_by(Calculation.created_at.desc())
        .all()
    )


# ----------------------------------------------------------
# READ a calculation by ID
# ----------------------------------------------------------
@router.get("/{calc_id}", response_model=CalculationRead)
def read_calculation(
    calc_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    calc = (
        db.query(Calculation)
        .filter(
            Calculation.id == calc_id,
            Calculation.user_id == user.id,
        )
        .first()
    )

    if not calc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found",
        )

    return calc


# ----------------------------------------------------------
# UPDATE an existing calculation
# ----------------------------------------------------------
@router.put("/{calc_id}", response_model=CalculationRead)
def update_calculation(
    calc_id: int,
    payload: CalculationCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    calc = (
        db.query(Calculation)
        .filter(
            Calculation.id == calc_id,
            Calculation.user_id == user.id,
        )
        .first()
    )

    if not calc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found",
        )

    # Recompute result using corrected factory logic
    result = compute_result(payload.type, payload.a, payload.b)

    calc.type = payload.type
    calc.a = payload.a
    calc.b = payload.b
    calc.result = result

    db.commit()
    db.refresh(calc)
    return calc


# ----------------------------------------------------------
# DELETE a calculation
# ----------------------------------------------------------
@router.delete("/{calc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_calculation(
    calc_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    calc = (
        db.query(Calculation)
        .filter(
            Calculation.id == calc_id,
            Calculation.user_id == user.id,
        )
        .first()
    )

    if not calc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found",
        )

    db.delete(calc)
    db.commit()
