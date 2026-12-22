from datetime import datetime


# ==========================================
# SAMPLE PRODUCT DATA
# ==========================================

products = [
    {
        "product_id": 1,
        "product_name": "Laptop",
        "category": "Electronics",
        "price": 55000
    },
    {
        "product_id": 2,
        "product_name": "Smartphone",
        "category": "Electronics",
        "price": 25000
    },
    {
        "product_id": 3,
        "product_name": "Headphones",
        "category": "Accessories",
        "price": 2000
    }
]


# ==========================================
# SAMPLE INVENTORY DATA
# ==========================================

inventory = [
    {
        "product_id": 1,
        "stock": 25,
        "minimum_stock": 10
    },
    {
        "product_id": 2,
        "stock": 5,
        "minimum_stock": 10
    },
    {
        "product_id": 3,
        "stock": 8,
        "minimum_stock": 15
    }
]


# ==========================================
# AUDIT STORAGE
# ==========================================

audit_records = []


# ==========================================
# PRODUCT BUSINESS LOGIC
# ==========================================

def get_all_products():

    return products


def get_product_by_id(product_id):

    for product in products:

        if product["product_id"] == product_id:
            return product

    return None


# ==========================================
# INVENTORY BUSINESS LOGIC
# ==========================================

def get_all_inventory():

    return inventory


def get_low_stock():

    low_stock_items = []

    for item in inventory:

        if item["stock"] < item["minimum_stock"]:

            low_stock_items.append(item)

    return low_stock_items


# ==========================================
# AUDIT BUSINESS LOGIC
# ==========================================

def create_audit_record(record):

    new_record = record.copy()

    new_record["audit_id"] = len(audit_records) + 1

    new_record["timestamp"] = datetime.now().isoformat()

    audit_records.append(new_record)

    return new_record


def get_all_audit_records():

    return audit_records