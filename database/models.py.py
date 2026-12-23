from db import get_connection


def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.executescript("""

    CREATE TABLE IF NOT EXISTS customers (
        customer_id TEXT PRIMARY KEY,
        customer_name TEXT NOT NULL,
        city TEXT,
        state TEXT,
        customer_segment TEXT,
        signup_date TEXT
    );

    CREATE TABLE IF NOT EXISTS sellers (
        seller_id TEXT PRIMARY KEY,
        seller_name TEXT NOT NULL,
        city TEXT,
        state TEXT,
        seller_rating REAL,
        joined_date TEXT
    );

    CREATE TABLE IF NOT EXISTS suppliers (
        supplier_id TEXT PRIMARY KEY,
        supplier_name TEXT NOT NULL,
        city TEXT,
        state TEXT,
        average_delivery_days INTEGER,
        contact_email TEXT
    );

    CREATE TABLE IF NOT EXISTS products (
        product_id TEXT PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        seller_id TEXT,
        unit_price_inr REAL,
        cost_price_inr REAL,
        product_rating REAL,
        FOREIGN KEY (seller_id)
            REFERENCES sellers(seller_id)
    );

    CREATE TABLE IF NOT EXISTS inventory (
        product_id TEXT PRIMARY KEY,
        available_stock INTEGER,
        reorder_level INTEGER,
        stock_status TEXT,
        last_restocked_date TEXT,
        FOREIGN KEY (product_id)
            REFERENCES products(product_id)
    );

    CREATE TABLE IF NOT EXISTS orders (
        order_id TEXT PRIMARY KEY,
        customer_id TEXT,
        order_date TEXT,
        order_status TEXT,
        shipping_city TEXT,
        shipping_state TEXT,
        FOREIGN KEY (customer_id)
            REFERENCES customers(customer_id)
    );

    CREATE TABLE IF NOT EXISTS order_items (
        order_item_id TEXT PRIMARY KEY,
        order_id TEXT,
        product_id TEXT,
        seller_id TEXT,
        quantity INTEGER,
        unit_price_inr REAL,
        item_total_inr REAL,

        FOREIGN KEY (order_id)
            REFERENCES orders(order_id),

        FOREIGN KEY (product_id)
            REFERENCES products(product_id),

        FOREIGN KEY (seller_id)
            REFERENCES sellers(seller_id)
    );

    CREATE TABLE IF NOT EXISTS payments (
        payment_id TEXT PRIMARY KEY,
        order_id TEXT,
        payment_method TEXT,
        payment_status TEXT,
        payment_amount_inr REAL,
        FOREIGN KEY (order_id)
            REFERENCES orders(order_id)
    );

    CREATE TABLE IF NOT EXISTS reviews (
        review_id TEXT PRIMARY KEY,
        order_id TEXT,
        customer_id TEXT,
        review_score INTEGER,
        review_comment TEXT,

        FOREIGN KEY (order_id)
            REFERENCES orders(order_id),

        FOREIGN KEY (customer_id)
            REFERENCES customers(customer_id)
    );

    CREATE TABLE IF NOT EXISTS audit_logs (
        audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
        action TEXT NOT NULL,
        product_id TEXT,
        decision TEXT NOT NULL,
        explanation TEXT NOT NULL,
        status TEXT DEFAULT 'Pending',
        timestamp TEXT
    );

    """)

    connection.commit()
    connection.close()

    print("All 10 database tables created successfully!")


if __name__ == "__main__":
    create_tables()