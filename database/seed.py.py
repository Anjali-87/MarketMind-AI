import csv
from pathlib import Path

from db import get_connection


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"


# Import order respects foreign-key relationships
DATASETS = [
    ("customers", "customers.csv"),
    ("sellers", "sellers.csv"),
    ("suppliers", "suppliers.csv"),
    ("products", "products.csv"),
    ("inventory", "inventory.csv"),
    ("orders", "orders.csv"),
    ("order_items", "order_items.csv"),
    ("payments", "payments.csv"),
    ("reviews", "reviews.csv")
]


def import_csv(cursor, table_name, file_name):

    file_path = DATA_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        columns = reader.fieldnames

        if not columns:
            raise ValueError(f"No columns found in {file_name}")

        column_names = ", ".join(columns)
        placeholders = ", ".join(["?"] * len(columns))

        query = f"""
            INSERT OR IGNORE INTO {table_name}
            ({column_names})
            VALUES ({placeholders})
        """

        rows = [
            tuple(row[column] for column in columns)
            for row in reader
        ]

        before = cursor.connection.total_changes

        cursor.executemany(query, rows)

        inserted = cursor.connection.total_changes - before

        print(
            f"{table_name}: "
            f"{inserted} records imported, "
            f"{len(rows) - inserted} skipped"
        )


def seed_database():

    connection = get_connection()

    try:
        connection.execute("PRAGMA foreign_keys = ON")

        with connection:

            cursor = connection.cursor()

            for table_name, file_name in DATASETS:
                import_csv(cursor, table_name, file_name)

        print("\nDatabase populated successfully!")

    except Exception as error:
        print("\nDatabase import failed:", error)
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    seed_database()