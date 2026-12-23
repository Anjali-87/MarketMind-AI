import streamlit as st

from components.metric_cards import show_metrics
from utils.api import get_api


def render_admin_dashboard():

    st.title("Admin Dashboard")

    st.write("Marketplace Operations Overview")

    # Fetch data from backend
    products = get_api("/products/")
    inventory = get_api("/inventory/")
    low_stock = get_api("/inventory/low-stock")

    # Count records
    def count_records(data, possible_keys):

        if isinstance(data, list):
            return len(data)

        if isinstance(data, dict):

            for key in possible_keys:

                if isinstance(data.get(key), list):
                    return len(data[key])

        return "—"

    # Display dashboard metrics
    show_metrics([
        (
            "Total Products",
            count_records(products, ["products", "items"]),
            "Catalogue"
        ),
        (
            "Inventory Records",
            count_records(inventory, ["inventory", "items"]),
            "Stock"
        ),
        (
            "Low Stock Alerts",
            count_records(low_stock, ["low_stock_items", "items"]),
            "Attention"
        )
    ])

    st.subheader("Operations Control Center")

    st.info(
        "Monitor products, inventory, demand forecasts, "
        "sellers, orders, and AI recommendations."
    )