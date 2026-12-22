import pandas as pd

def analyze_inventory(df):
    print("\nInventory Analysis")
    print("------------------")

    print("Total products:", len(df))

    print("Total stock:", df["quantity"].sum())

    print("\nLow Stock Products:")

    low_stock = df[df["quantity"] <= df["reorder_level"]]

    print(low_stock)

    return low_stock