from fastapi import APIRouter, HTTPException

from backend.services.business_logic import (
    get_all_inventory,
    get_low_stock
)

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


# Get all inventory records
@router.get("/")
def get_inventory():

    return {
        "success": True,
        "inventory": get_all_inventory()
    }


# Get products with low stock
@router.get("/low-stock")
def low_stock_alerts():

    return {
        "success": True,
        "low_stock_items": get_low_stock()
    }


# Get inventory details of a particular product
@router.get("/{product_id}")
def get_inventory_item(product_id: int):

    inventory = get_all_inventory()

    for item in inventory:

        if item["product_id"] == product_id:

            return {
                "success": True,
                "inventory": item
            }

    raise HTTPException(
        status_code=404,
        detail="Inventory record not found"
    )