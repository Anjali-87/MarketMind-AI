
from db import get_connection

connection = get_connection()
cursor = connection.cursor()

query = """
SELECT
    strftime('%Y-%m', o.order_date) AS month,
    SUM(oi.item_total_inr) AS monthly_revenue,
    COUNT(DISTINCT o._id) AS total_orders
FROM orders o
JOIN order_items oi
    ON o._id = oi.order_id
GROUP BY month
ORDER BY month;
"""

cursor.execute(query)

print("\nMONTHLY SALES REPORT")
print("--------------------")

for row in cursor.fetchall():
    print(
        "Month:", row["month"],
        "| Revenue: ₹", row["monthly_revenue"],
        "| Orders:", row["total_orders"]
    )

connection.close()
