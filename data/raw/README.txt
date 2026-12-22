MarketMind-AI sample e-commerce dataset
========================================
All records in these CSV files are SYNTHETIC and created for learning, prototyping,
database design, SQL practice, dashboards, and demo workflows. They are not real
customer, seller, or transaction records.

Files:
- products.csv: product catalogue and seller mapping
- sellers.csv: seller details
- customers.csv: customer profiles
- orders.csv: order headers
- order_items.csv: line items within orders
- payments.csv: payment information
- reviews.csv: customer feedback
- inventory.csv: current stock snapshot
- suppliers.csv: supplier information

Key relationships:
- products.seller_id -> sellers.seller_id
- orders.customer_id -> customers.customer_id
- order_items.order_id -> orders.order_id
- order_items.product_id -> products.product_id
- order_items.seller_id -> sellers.seller_id
- payments.order_id -> orders.order_id
- reviews.order_id -> orders.order_id
- reviews.customer_id -> customers.customer_id
- inventory.product_id -> products.product_id

Currency: INR (Indian Rupees).
Dates use YYYY-MM-DD.
