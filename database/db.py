
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "marketmind.db"

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

if __name__ == "__main__":
    try:
        connection = get_connection()
        print("Successfully connected to database!")

        cursor = connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        
        tables = cursor.fetchall()

        print("\nAvailable tables:")
        for table in tables:
            print(table["name"])

        connection.close()

    except sqlite3.Error as error:
        print("Database error:", error)
