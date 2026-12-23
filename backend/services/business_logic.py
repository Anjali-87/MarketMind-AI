from datetime import datetime

from database.db import get_connection


# ==========================================
# PRODUCT BUSINESS LOGIC
# ==========================================

def get_all_products():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            product_id,
            product_name,
            category,
            seller_id,
            unit_price_inr AS price,
            cost_price_inr,
            product_rating
        FROM products
    """)

    products = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return products


def get_product_by_id(product_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            product_id,
            product_name,
            category,
            seller_id,
            unit_price_inr AS price,
            cost_price_inr,
            product_rating
        FROM products
        WHERE product_id = ?
    """, (product_id,))

    row = cursor.fetchone()

    connection.close()

    return dict(row) if row else None


# ==========================================
# INVENTORY BUSINESS LOGIC
# ==========================================

def get_all_inventory():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            product_id,
            available_stock AS stock,
            reorder_level AS minimum_stock,
            stock_status,
            last_restocked_date
        FROM inventory
    """)

    inventory = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return inventory


def get_low_stock():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            product_id,
            available_stock AS stock,
            reorder_level AS minimum_stock,
            stock_status
        FROM inventory
        WHERE available_stock <= reorder_level
    """)

    low_stock_items = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return low_stock_items


# ==========================================
# AUDIT BUSINESS LOGIC
# ==========================================

def create_audit_record(record):

    new_record = record.copy()

    new_record["timestamp"] = datetime.now().isoformat()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO audit_logs (
            action,
            product_id,
            decision,
            explanation,
            status,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        new_record["action"],
        new_record.get("product_id"),
        new_record["decision"],
        new_record["explanation"],
        new_record.get("status", "Pending"),
        new_record["timestamp"]
    ))

    new_record["audit_id"] = cursor.lastrowid

    connection.commit()
    connection.close()

    return new_record


def get_all_audit_records():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM audit_logs
        ORDER BY audit_id DESC
    """)

    audit_records = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return audit_records