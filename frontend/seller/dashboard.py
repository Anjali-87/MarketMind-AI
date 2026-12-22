import streamlit as st

from components.metric_cards import show_metrics


def render_seller_dashboard():

    st.title("Seller Dashboard")

    st.write("Manage your marketplace business.")

    show_metrics([
        ("My Products", "—", "Catalogue"),
        ("My Inventory", "—", "Stock"),
        ("My Orders", "—", "Orders")
    ])

    st.subheader("Seller Workspace")

    st.info(
        "Manage your products, monitor inventory, "
        "track orders, and analyze business performance."
    )