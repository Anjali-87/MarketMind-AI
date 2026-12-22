import streamlit as st

from components.metric_cards import show_metrics
from utils.api import get_api


def render_admin_dashboard():

    st.title("Admin Dashboard")

    st.write("Marketplace Operations Overview")

    products = get_api("/products/")
    inventory = get_api("/inventory/")
    low_stock = get_api("/inventory/low-stock")

    def count_records(data):
        if isinstance(data, list):
            return len(data)
        if isinstance(data, dict):
            for key in ["items", "products", "inventory"]:
                if isinstance(data.get(key), list):
                    return len(data[key])
        return "—"

    show_metrics([
        ("Total Products", count_records(products), "Catalogue"),
        ("Inventory Records", count_records(inventory), "Stock"),
        ("Low Stock Alerts", count_records(low_stock), "Attention")
    ])

    st.subheader("Operations Control Center")

    st.info(
        "Monitor products, inventory, demand forecasts, "
        "sellers, orders, and AI recommendations."
    )