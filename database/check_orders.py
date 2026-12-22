
from db import get_connection

connection = get_connection()
cursor = connection.cursor()

cursor.execute("PRAGMA table_info(order_items)")

for column in cursor.fetchall():
    print(column["name"])

connection.close()
