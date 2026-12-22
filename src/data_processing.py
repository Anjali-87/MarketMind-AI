
import pandas as pd
from pathlib import Path

# Dataset folder
DATA_FOLDER = Path("data/raw")

# CSV files
files = {
    "products": "products.csv",
    "customers": "customers.csv",
    "sellers": "sellers.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "payments": "payments.csv",
    "reviews": "reviews.csv",
    "inventory": "inventory.csv",
    "suppliers": "suppliers.csv"
}

# Load and inspect every dataset
for name, filename in files.items():

    file_path = DATA_FOLDER / filename

    df = pd.read_csv(file_path)

    print("\n------------------------------")
    print("Dataset:", name)
    print("------------------------------")

    print("Number of rows:", len(df))
    print("Number of columns:", len(df.columns))

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 records:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())
    # Check data quality
print("\n========== DATA QUALITY REPORT ==========")

for name, filename in files.items():

    file_path = DATA_FOLDER / filename
    df = pd.read_csv(file_path)

    print(f"\nDataset: {name}")
    print("Duplicate rows:", df.duplicated().sum())
    print("Missing values:", df.isnull().sum().sum())