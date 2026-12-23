import streamlit as st

from utils.api import get_api
from components.metric_cards import show_metrics


def render_seller_dashboard():

    st.title("Seller Dashboard")

    st.write("Manage your marketplace business.")

    # Fetch backend data
    products_response = get_api("/products/")
    inventory_response = get_api("/inventory/")

    products = products_response.get("products", []) if products_response else []
    inventory = inventory_response.get("inventory", []) if inventory_response else []

    # Display dynamic metrics
    show_metrics([
        ("My Products", len(products), "Total Products"),
        ("My Inventory", len(inventory), "Stock Records"),
        ("My Orders", "—", "Orders")
    ])

    st.subheader("Seller Workspace")

    st.info(
        "Manage your products, monitor inventory, "
        "track orders, and analyze business performance."
    )