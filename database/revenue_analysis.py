
from db import get_connection

connection = get_connection()
cursor = connection.cursor()

query = """
SELECT
    SUM(item_total_inr) AS total_revenue,
    SUM(quantity) AS total_items_sold,
    AVG(item_total_inr) AS average_item_value
FROM order_items;
"""

cursor.execute(query)
result = cursor.fetchone()

print("\nMARKETMIND AI - REVENUE ANALYSIS")
print("--------------------------------")
print("Total Revenue: ₹", result["total_revenue"])
print("Total Items Sold:", result["total_items_sold"])
print("Average Item Value: ₹", round(result["average_item_value"], 2))

connection.close()

