from fastapi import APIRouter, HTTPException

from database.db import get_connection

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


# Get all payments
@router.get("/")
def get_all_payments():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            payment_id,
            order_id,
            payment_method,
            payment_status,
            payment_amount_inr
        FROM payments
        ORDER BY payment_id
    """)

    payments = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return {
        "success": True,
        "total_payments": len(payments),
        "payments": payments
    }


# Get payment by ID
@router.get("/{payment_id}")
def get_payment(payment_id: str):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM payments WHERE payment_id = ?",
        (payment_id,)
    )

    payment = cursor.fetchone()

    connection.close()

    if payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return {
        "success": True,
        "payment": dict(payment)
    }