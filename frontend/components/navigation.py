import streamlit as st


MENUS = {

    "customer": [
        "Overview",
        "Product Discovery",
        "Product Comparison",
        "Wishlist",
        "Order Tracking",
        "Customer Support"
    ],

    "admin": [
        "Overview",
        "Product Management",
        "Inventory Management",
        "Demand Forecasting",
        "Replenishment Planning",
        "Seller Management",
        "Order Monitoring",
        "AI Insights",
        "What-if Analysis",
        "Audit & Review"
    ],

    "seller": [
        "Overview",
        "My Products",
        "My Inventory",
        "My Orders",
        "Seller Analytics"
    ]

}


def render_navigation(role):

    st.sidebar.markdown("---")

    st.sidebar.markdown("### Navigation")

    selected_page = st.sidebar.radio(
        "Select Page",
        MENUS.get(role, ["Overview"]),
        label_visibility="collapsed"
    )

    return selected_page