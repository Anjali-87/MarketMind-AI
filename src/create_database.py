
import pandas as pd
import sqlite3
from pathlib import Path

DATA_FOLDER = Path("data/raw")
DB_FOLDER = Path("database")
DB_FOLDER.mkdir(exist_ok=True)

DB_PATH = DB_FOLDER / "marketmind.db"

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

connection = sqlite3.connect(DB_PATH)

for table_name, filename in files.items():
    file_path = DATA_FOLDER / filename
    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(f"{table_name} table created: {len(df)} records")

connection.close()

print("\nDatabase created successfully!")
print("Database location:", DB_PATH)
