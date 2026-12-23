from fastapi import APIRouter, HTTPException

from database.db import get_connection

router = APIRouter(
    prefix="/sellers",
    tags=["Sellers"]
)


# Get all sellers
@router.get("/")
def get_all_sellers():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM sellers
        ORDER BY seller_id
    """)

    sellers = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return {
        "success": True,
        "total_sellers": len(sellers),
        "sellers": sellers
    }


# Get seller by ID
@router.get("/{seller_id}")
def get_seller(seller_id: str):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM sellers WHERE seller_id = ?",
        (seller_id,)
    )

    seller = cursor.fetchone()
    connection.close()

    if seller is None:
        raise HTTPException(
            status_code=404,
            detail="Seller not found"
        )

    return {
        "success": True,
        "seller": dict(seller)
    }