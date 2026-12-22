def check_business_rules(product):

    # Check product format
    if not isinstance(product, dict):
        return False, "Product must be a dictionary"

    # Get product details
    price = product.get("price")
    quantity = product.get("quantity")

    # Check missing values
    if price is None:
        return False, "Product price is required"

    if quantity is None:
        return False, "Product quantity is required"

    # Check data types
    if isinstance(price, bool) or not isinstance(price, (int, float)):
        return False, "Price must be numeric"

    if isinstance(quantity, bool) or not isinstance(quantity, int):
        return False, "Quantity must be an integer"

    # Check business conditions
    if price < 0:
        return False, "Price cannot be negative"

    if quantity < 0:
        return False, "Quantity cannot be negative"

    return True, "Business rules passed"


# Test the function
sample_product = {
    "product": "Laptop",
    "price": 50000,
    "quantity": 10
}

result = check_business_rules(sample_product)

print(result)