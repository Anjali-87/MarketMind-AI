import streamlit as st
from utils.api import get_api
from components.data_view import show_table


def render():

    st.title("Inventory Management")

    st.write("Monitor stock availability.")

    st.subheader("All Inventory")

    inventory = get_api("/inventory/")
    show_table(inventory)

    st.subheader("Low Stock Alerts")

    low_stock = get_api("/inventory/low-stock")
    show_table(low_stock)