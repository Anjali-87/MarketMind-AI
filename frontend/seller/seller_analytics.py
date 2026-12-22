import streamlit as st
from components.metric_cards import show_metrics


def render():

    st.title("Seller Analytics")

    st.write("Understand your marketplace performance.")

    show_metrics([
        ("Total Sales", "—", "Sales"),
        ("Best Selling Product", "—", "Product"),
        ("Inventory Status", "—", "Stock")
    ])

    st.subheader("Business Insights")

    st.info(
        "Connect seller analytics APIs to display "
        "sales trends, product performance, and inventory insights."
    )