
from db import get_connection

connection = get_connection()
cursor = connection.cursor()

cursor.execute("PRAGMA table_info(inventory)")

columns = cursor.fetchall()

print("INVENTORY TABLE COLUMNS:")

for column in columns:
    print(column["name"])

connection.close()
