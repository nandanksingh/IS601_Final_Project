# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Reports / Analytics Router
# File: app/routers/reports.py
# ----------------------------------------------------------
# Description:
# Provides read-only analytical summaries for calculations
# performed by the authenticated user. The summary includes:
#
#   • Total number of calculations
#   • Count per operation type (add, subtract, power, etc.)
#   • Average operand values (avg(a), avg(b))
# ----------------------------------------------------------

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.dbase import get_db
from app.auth.dependencies import get_current_user
from app.models.cal_models import Calculation

router = APIRouter(prefix="/reports", tags=["Reports"])


# ----------------------------------------------------------
# REPORT SUMMARY ENDPOINT
# ----------------------------------------------------------
@router.get("/summary")
def report_summary(user=Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Return an analytics summary for the logged-in user.

    Includes:
        - Total calculations
        - Counts grouped by operation type
        - Average operand values (avg(a), avg(b))
    """

    # -------- TOTAL CALCULATIONS --------
    total = (
        db.query(func.count(Calculation.id))
        .filter(Calculation.user_id == user.id)
        .scalar()
    )

    # -------- COUNT BY OPERATION TYPE --------
    by_type = (
        db.query(Calculation.type, func.count(Calculation.id))
        .filter(Calculation.user_id == user.id)
        .group_by(Calculation.type)
        .all()
    )

    # Convert list of tuples → dict
    by_type_dict = {row[0]: row[1] for row in by_type}

    # Ensure all operations appear, even if count = 0
    all_ops = [
        "add",
        "subtract",
        "multiply",
        "divide",
        "power",
        "modulus",
        "percentage",
    ]
    for op in all_ops:
        by_type_dict.setdefault(op, 0)

    # -------- AVERAGE OPERANDS --------
    avg_a = (
        db.query(func.avg(Calculation.a))
        .filter(Calculation.user_id == user.id)
        .scalar()
    )
    avg_b = (
        db.query(func.avg(Calculation.b))
        .filter(Calculation.user_id == user.id)
        .scalar()
    )

    # Handle cases where user has ZERO calculations
    avg_a = float(avg_a) if avg_a is not None else 0.0
    avg_b = float(avg_b) if avg_b is not None else 0.0

    # -------- BUILD RESPONSE --------
    return {
        "total": total,
        "by_type": by_type_dict,
        "avg_a": avg_a,
        "avg_b": avg_b,
    }
