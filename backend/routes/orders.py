from fastapi import APIRouter, HTTPException

from database.db import get_connection

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


# Get all orders
@router.get("/")
def get_all_orders():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            o.order_id,
            o.customer_id,
            c.customer_name,
            o.order_date,
            o.order_status,
            o.shipping_city,
            o.shipping_state
        FROM orders o
        LEFT JOIN customers c
        ON o.customer_id = c.customer_id
        ORDER BY o.order_date DESC
    """)

    orders = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return {
        "success": True,
        "total_orders": len(orders),
        "orders": orders
    }


# Get order by ID
@router.get("/{order_id}")
def get_order(order_id: str):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM orders
        WHERE order_id = ?
    """, (order_id,))

    order = cursor.fetchone()

    connection.close()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return {
        "success": True,
        "order": dict(order)
    }