def generate_alerts(df):

    low_stock = df[df["quantity"] <= df["reorder_level"]]

    print("\nSTOCK ALERTS")
    print("------------")

    if low_stock.empty:
        print("All products have sufficient stock.")

    else:
        for _, product in low_stock.iterrows():
            print(
                f"Alert: {product['product_name']} "
                f"has only {product['quantity']} units left!"
            )