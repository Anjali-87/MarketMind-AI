from fastapi import APIRouter, HTTPException

from backend.services.business_logic import (
    get_all_products,
    get_product_by_id
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# Get all products
@router.get("/")
def get_products():

    return {
        "success": True,
        "products": get_all_products()
    }


# Get a product using its ID
@router.get("/{product_id}")
def get_product(product_id: str):

    product = get_product_by_id(product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "success": True,
        "product": product
    }