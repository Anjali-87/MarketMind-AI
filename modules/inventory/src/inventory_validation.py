def validate_inventory(df):

    required_columns = [
        "product_name",
        "quantity",
        "reorder_level"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    if df[["quantity", "reorder_level"]].isnull().any().any():
        raise ValueError("Quantity or reorder level contains empty values.")

    if (df["quantity"] < 0).any():
        raise ValueError("Quantity cannot be negative.")

    print("Inventory validation successful!")
    return True